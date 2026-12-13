// Compare the conditional copy rules only on actual consecutive input letters.
#define LETTER_LIBRARY
#include "letter.cpp"

using Multi = array<double,4>;
using States = array<Multi,18>;
struct Switch:Reader {
    vector<Multi> weight;
    vector<array<int,4>> control;
    void permute(int base_seed) {
        // If the other ring moves through a half turn, both pointers are
        // now opposite. The destination depends on which ring moved alone.
        // Shuffle which old separation supplies the tail. Preserve the
        // initial movement, all later destinations and the blocked settings.
        control.assign(m, {});
        for(int channel=0;channel<4;channel++) {
            map<int,vector<int>> groups;
            for(int j=0;j<m;j++) {
                auto &e=edges[j];
                weight[j].fill(weight[j][2]);
                control[j][channel]=e.a;
                if(e.d==34 && ((e.a^e.b)&1)) {
                    assert(e.b/2==34 && weight[j][2]==1.);
                    groups[e.b].push_back(j);
                }
            }
            int seed=base_seed+channel;
            mt19937 gen(seed);
            for(auto &[dest,v]:groups) {
                vector<int> p=v;
                if(seed) shuffle(p.begin(),p.end(),gen);
                for(size_t i=0;i<v.size();i++) control[v[i]][channel]=edges[p[i]].a;
            }
        }
    }
    vector<States> buffer;
    vector<Multi> rest;
    Switch(const string &path,const string &alphabet,double eps):Reader(path,false),weight(m){
        noise=eps;
        for(int p=0;p<17;p++) {
            key[p]=letters.find(alphabet.at(p));
            assert(key[p]>=0 && key[p]<17);
        }
        vector<int> all(n),changed(n);
        for(auto &e:edges) if(e.d==34) {
            all[e.a]++;
            if((e.a^e.b)&1)changed[e.a]++;
        }
        for(int j=0;j<m;j++) {
            auto &e=edges[j];
            weight[j].fill(copies[j]);
            if(e.d%17==0) {
                bool turnover=(e.a^e.b)&1;
                assert(all[e.a]>0 && all[e.a]==changed[e.a]+1);
                weight[j][1]=e.d==34 ? 1./all[e.a] : 0.;
                weight[j][2]=e.d==34 && (turnover || !changed[e.a]);
                weight[j][3]=e.d==34 && !turnover;
            }
        }
        for(int p=0;p<18;p++) for(int d=0;d<17;d++)
            source[d][p]=(1-noise)*language[key[d]][key[p]]/(p==17?17.:1.);
    }

    Multi predict(const Row &row) {
        int l=row.x.size();
        buffer.resize((l+1)*n);
        for(int s=0;s<n;s++) for(auto &v:buffer[l*n+s]) v.fill(1.);
        rest.resize(l+1);
        rest[l].fill(1.);
        for(int i=l-1;i>=0;i--) {
            States *u=&buffer[i*n];
            Multi eps{};
            for(int j=0;j<4;j++) eps[j]=noise*base[int(row.x[i])]*rest[i+1][j];
            for(int s=0;s<n;s++) u[s].fill(eps);
            for(auto ids:row.hits[i]) for(int id:*ids) {
                auto &e=edges[id];
                int k=min(l,i+int(e.word.size())), delta=e.d%17;
                States &after=buffer[k*n+e.b];
                States &before=u[e.a];
                Multi first{};
                bool replace=!control.empty() && e.d==34 && ((e.a^e.b)&1);
                for(int d=0;d<17;d++){
                    int p=(d+17-delta)%17;
                    for(int j=0;j<4;j++) {
                        if(replace) u[control[id][j]][p][j]+=after[d][j]*source[d][p]*weight[id][j];
                        else before[p][j]+=after[d][j]*source[d][p]*weight[id][j];
                        first[j]+=after[d][j]*source[d][17];
                    }
                }
                // No doublet condition when the preceding letter is unknown.
                for(int j=0;j<4;j++) before[17][j]+=first[j]*copies[id];
            }
            rest[i].fill(0.);
            for(int s=0;s<n;s++) for(int j=0;j<4;j++) rest[i][j]+=u[s][17][j]/n;
        }
        return rest[0];
    }
};

int main(int argc,char **argv){
    if(argc!=5 && argc!=6){cerr<<"opposite latin17 fold alphabet eps [seed] < graph\n";return 1;}
    Switch s(argv[1],argv[3],stod(argv[4]));
    int fold=stoi(argv[2]);
    s.train_base(fold);
    if(argc==6)s.permute(stoi(argv[5]));
    cout<<setprecision(12);
    for(auto &row:s.data) if(row.fold==fold) {
        Multi p=s.predict(row);
        cout<<row.folio<<" "<<row.x.size();
        for(double q:p) {
            assert(q>0 && q<=1.);
            cout<<" "<<log2(q);
        }
        cout<<"\n";
    }
}
