// Ciphertext likelihood with a hidden letter before each movement.
// Use the same input parser and training-alphabet frequencies as flow.cpp.
#define FLOW_LIBRARY
#include "flow.cpp"
#include <array>
#include <fstream>
#include <random>

using V = array<double,18>;
using Table = array<V,17>; // current letter first, predecessor second
using Key = array<int,18>;
const string letters = "abcdefghilmnorstu";

struct Reader: Model {
    Table language{}, bits{}, source{}, pairs{};
    Key key{};
    vector<double> copies;
    vector<V> left, right, incoming, average;
    mt19937 rng{5717};

    Reader(const string &path,bool reset):Model(reset,68),copies(m) {
        ifstream file(path);
        for(int p=0;p<18;p++) {
            double total=0;
            for(int d=0;d<17;d++) {
                file >> language[d][p];
                assert(file && language[d][p]>0);
                bits[d][p]=log2(language[d][p]);
                total+=language[d][p];
                source[d][p]=1./17;
            }
            assert(abs(total-1)<1e-8);
        }
        vector<int> legal(n*17);
        for(auto &e:edges) legal[17*e.a+e.d%17]++;
        for(int v:legal) assert(v>0);
        for(int j=0;j<m;j++) copies[j]=1./legal[17*edges[j].a+edges[j].d%17];
        iota(key.begin(),key.end(),0);
        fill(theta.begin(),theta.end(),0.25);
    }

    double score_letters(const Row &row,bool fit) {
        int l=row.x.size();
        right.resize((l+1)*n);
        average.resize(l+1);
        for(int s=0;s<n;s++) right[l*n+s].fill(1.);
        average[l].fill(1.);
        for(int i=l-1;i>=0;i--) {
            V* v=&right[n*i];
            double err=noise*base[int(row.x[i])]*average[i+1][17];
            for(int s=0;s<n;s++) v[s].fill(err);
            for(auto ids:row.hits[i]) for(int j:*ids) {
                auto &e=edges[j];
                int k=min(l,i+int(e.word.size())), d=e.d%17;
                double coeff=(1-noise)*copies[j]*(reset?average[k][d]:right[n*k+e.b][d]);
                for(int p=0;p<18;p++) v[e.a][p]+=source[d][p]*coeff;
            }
            V &mu=average[i];
            mu.fill(0.);
            for(int s=0;s<n;s++) for(int p=reset?0:17;p<18;p++) mu[p]+=v[s][p]/n;
        }
        double prob0=average[0][17];
        assert(prob0>0);
        if(!fit) return log2(prob0);
        left.assign(l*n,V{});
        incoming.assign(l+1,V{});
        incoming[0][17]=1./prob0;
        double reached=0;
        for(int i=0;i<l;i++) {
            V* v=&left[n*i];
            double total=0;
            for(int s=0;s<n;s++) for(int p=0;p<18;p++) {
                if(reset || p==17) v[s][p]+=incoming[i][p]/n;
                total+=v[s][p];
            }
            double err=total*noise*base[int(row.x[i])];
            errors+=err*average[i+1][17];
            if(i+1==l) reached+=err;
            else incoming[i+1][17]+=err;
            for(auto ids:row.hits[i]) for(int j:*ids) {
                auto &e=edges[j];
                int k=min(l,i+int(e.word.size())), d=e.d%17;
                double suffix=reset?average[k][d]:right[n*k+e.b][d];
                double mass=0.;
                for(int p=0;p<18;p++) {
                    double part=v[e.a][p]*source[d][p]*((1-noise)*copies[j]);
                    mass+=part;
                    pairs[d][p]+=part*suffix;
                }
                count[j]+=mass*suffix;
                if(k==l) reached+=mass;
                else if(reset) incoming[k][d]+=mass;
                else left[k*n+e.b][d]+=mass;
            }
        }
        assert(abs(reached-1.)<1e-7);
        return log2(prob0);
    }

    double objective(const Key &a) const {
        double value=0;
        for(int d=0;d<17;d++) for(int p=0;p<18;p++)
            value+=pairs[d][p]*bits[a[d]][a[p]];
        return value;
    }

    void weight_copies(bool local) {
        // Per residue, condition its four weights on the legal moves at each state.
        vector<double> used(n*17), demand(68,1.);
        for(int j=0;j<m;j++) {
            Edge &e=edges[j];
            used[e.a*17+e.d%17]+=count[j];
            demand[e.d]+=count[j];
        }
        for(int it=0;it<25;it++){
            vector<double> z(n*17), exposure(68), bound(17);
            for(auto &e:edges) z[e.a*17+e.d%17]+=theta[e.d];
            for(auto &e:edges) {
                int i=e.a*17+e.d%17;
                exposure[e.d]+=used[i]/z[i];
                bound[e.d%17]=max(bound[e.d%17],exposure[e.d]);
            }
            for(int d=0;d<68;d++){
                double cap=bound[d%17];
                theta[d]=(demand[d]+theta[d]*(cap-exposure[d]))/(4.+cap);
            }
        }
        update_copies();
        if(local) {
            // Shrink the state-specific estimates toward two global draws.
            for(int j=0;j<m;j++) {
                Edge &e=edges[j];
                copies[j]=(count[j]+2*copies[j])/(used[17*e.a+e.d%17]+2);
            }
        }
    }

    void update_copies() {
        vector<double> z(n*17);
        for(auto &e:edges) z[e.a*17+e.d%17]+=theta[e.d];
        for(int j=0;j<m;j++) {
            Edge &e=edges[j];
            copies[j]=theta[e.d]/z[e.a*17+e.d%17];
        }
    }

    void fit_key() {
        // The data for this assignment are fractional posterior bigram counts.
        double best=objective(key);
        for(int trial=0;trial<40;trial++) {
            Key a=key;
            if(trial) shuffle(a.begin(),a.begin()+17,rng);
            double here=objective(a);
            for(;;) {
                int u=-1,v=-1;
                for(int i=0;i<17;i++) for(int j=0;j<i;j++) {
                    swap(a[i],a[j]);
                    double next=objective(a);
                    if(next>here+1e-8) { u=i; v=j; here=next; }
                    swap(a[i],a[j]);
                }
                if(u<0) break;
                swap(a[u],a[v]);
            }
            if(here>best+1e-8) { best=here; key=a; }
        }
        for(int d=0;d<17;d++) for(int p=0;p<18;p++) source[d][p]=language[key[d]][key[p]];
    }

    string alphabet() const {
        string result;
        for(int d=0;d<17;d++) result+=letters[key[d]];
        return result;
    }

    void fit_letters(int test,int warm,int hard,int learn) {
        train_base(test);
        for(int it=0;it<=warm+hard;it++) {
            bool eval=it==0 || it==warm || it==warm+1 || it==warm+hard || it%5==0;
            double train=0,held=0;
            int units=0,size=0;
            errors=0;
            pairs=Table{};
            fill(count.begin(),count.end(),0.);
            for(auto &row:data) {
                if(row.fold!=test) {
                    train+=score_letters(row,it<warm+hard);
                    units+=int(row.x.size());
                } else if(eval) {
                    held+=score_letters(row,false);
                    size+=int(row.x.size());
                }
            }
            if(eval) cout<<"round "<<it<<" "<<units<<" "<<-train/units<<" "<<size<<" "<<-held/size
                         <<" "<<noise<<" "<<(it<=warm?"-":alphabet())<<endl;
            if(it==warm+hard) break;
            double steps=0;
            for(int p=0;p<18;p++) {
                double sum=0;
                for(int d=0;d<17;d++) sum+=pairs[d][p];
                steps+=sum;
                if(it<warm) for(int d=0;d<17;d++) source[d][p]=(pairs[d][p]+1)/(sum+17);
            }
            noise=(errors+1)/(steps+errors+2);
            if(it>=warm) fit_key();
            if(learn) weight_copies(learn==2);
        }
        if(learn) {
            cout<<"copies";
            for(double x:theta) cout<<" "<<x;
            cout<<endl;
            if(learn==2) {
                cout<<"local";
                for(double x:copies) cout<<" "<<x;
                cout<<endl;
            }
        }
    }
};

#ifndef LETTER_LIBRARY
int main(int argc,char **argv){
    if(argc!=6 && argc!=7){cerr<<"letter model test_fold free_iterations Latin_iterations reset [learn_weights] < graph\n";return 1;}
    cout<<setprecision(12);
    Reader model(argv[1],stoi(argv[5]));
    model.fit_letters(stoi(argv[2]),stoi(argv[3]),stoi(argv[4]),argc==7 ? stoi(argv[6]) : 0);
}
#endif
