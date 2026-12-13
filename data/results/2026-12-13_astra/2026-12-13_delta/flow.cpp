// Predict joined text under a distribution on physical displacements.
// Each fragment is a fixed-length prefix. The final emission can overhang.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <map>
#include <numeric>
#include <string>
#include <vector>
using namespace std;

struct Edge {
    int a, b, d;
    string word;
};
struct Row {
    int folio, fold;
    string x;
    vector<vector<const vector<int>*>> hits;
};
struct Model {
    int n, m, classes;
    bool reset;
    vector<Edge> edges;
    vector<Row> data;
    vector<double> prob, theta, base, count, beta, alpha, mean;
    map<string, vector<int>> exact, partial;
    double noise = 0.1, errors = 0;
    int longest = 0;

    Model(bool reset, int classes): classes(classes), reset(reset), theta(classes,1./classes),base(128,1.) {
        cin >> n >> m;
        assert(cin && n>0 && m>0 && classes>0 && 68%classes==0);
        edges.resize(m);
        prob.resize(m);
        count.resize(m);
        for (int j=0;j<m;j++) {
            Edge &e=edges[j];
            cin >> e.a >> e.b >> e.d >> e.word;
            e.d%=classes;
            assert(cin && !e.word.empty() && e.a>=0 && e.b>=0 && e.a<n && e.b<n);
            longest=max(longest,int(e.word.size()));
            exact[e.word].push_back(j);
            for (int i=1;i<int(e.word.size());i++) partial[e.word.substr(0,i)].push_back(j);
        }
        Row row;
        while (cin>>row.folio>>row.fold>>row.x) {
            int length=row.x.size();
            row.hits.assign(length,{});
            for(int i=0;i<length;i++){
                for(int l=1;l<=min(length-i,longest);l++){
                    auto it=exact.find(row.x.substr(i,l));
                    if(it!=exact.end()) row.hits[i].push_back(&it->second);
                }
                if(length-i<longest) {
                    auto it=partial.find(row.x.substr(i));
                    if(it!=partial.end()) row.hits[i].push_back(&it->second);
                }
            }
            data.push_back(row);
        }
        assert(!data.empty());
    }

    void train_base(int test) {
        // Add one pseudocount per possible output symbol.
        fill(base.begin(),base.end(),0.);
        for (char c:string("abcdefghijklmnopqrstuvwxyzN")) base[int(c)]=1.;
        for(auto &row:data) if(row.fold!=test) for(char c:row.x) {
            assert(base[int(c)]>0);
            base[int(c)]++;
        }
        double total=accumulate(base.begin(),base.end(),0.);
        for(double &p:base) p/=total;
    }

    void prepare() {
        vector<double> z(n);
        for(auto &e:edges) z[e.a]+=theta[e.d];
        for(double value:z) assert(value>0);
        for(int j=0;j<m;j++){
            auto &e=edges[j];
            prob[j]=(1-noise)*theta[e.d]/z[e.a];
        }
        fill(count.begin(),count.end(),0.);
        errors=0;
    }

    double score(const Row &row,bool fit) {
        int l=row.x.size();
        beta.resize(n*(l+1));
        mean.resize(l+1);
        fill(beta.begin()+n*l,beta.end(),1.);
        mean[l]=1.;
        for (int i=l-1;i>=0;i--) {
            double *v=&beta[i*n];
            fill(v,v+n,noise*base[int(row.x[i])]*mean[i+1]);
            for(auto ids:row.hits[i]) for(int j:*ids) {
                auto &e=edges[j];
                int k=min(l,i+int(e.word.size()));
                v[e.a]+=prob[j]*(reset?mean[k]:beta[k*n+e.b]);
            }
            mean[i]=accumulate(v,v+n,0.)/n;
            assert(mean[i]>0);
        }
        if(!fit) return log2(mean[0]);
        // Forward messages divided by the probability of the full observed prefix.
        // Entries in spread are masses spread uniformly over every destination.
        alpha.assign(n*l,0.);
        vector<double> spread(l+1);
        spread[0]=1./mean[0];
        assert(isfinite(spread[0]));
        for(int i=0;i<l;i++) {
            double *v=&alpha[n*i];
            double total=0;
            for(int s=0;s<n;s++){
                v[s]+=spread[i]/n;
                total+=v[s];
            }
            double escape=total*noise*base[int(row.x[i])];
            spread[i+1]+=escape;
            errors+=escape*mean[i+1];
            for(auto ids:row.hits[i]) for(int j:*ids) {
                auto &e=edges[j];
                int k=min(l,i+int(e.word.size()));
                double p=v[e.a]*prob[j];
                count[j]+=p*(reset?mean[k]:beta[k*n+e.b]);
                if(k==l) spread[k]+=p;
                else if(reset) spread[k]+=p;
                else alpha[n*k+e.b]+=p;
            }
        }
        assert(abs(spread[l]-1.)<1e-7);
        return log2(mean[0]);
    }

    void update() {
        vector<double> used(n),demand(classes,1.);
        for(int j=0;j<m;j++) {
            auto &e=edges[j];
            used[e.a]+=count[j];
            demand[e.d]+=count[j];
        }
        double steps=accumulate(used.begin(),used.end(),0.);
        noise=(errors+1.)/(steps+errors+2.);
        // Iteratively impute the movements rejected in each state.
        for(int it=0;it<25;it++) {
            vector<double> z(n), exposure(classes);
            for(auto &e:edges) z[e.a]+=theta[e.d];
            for(auto &e:edges) exposure[e.d]+=used[e.a]/z[e.a];
            double bound=*max_element(exposure.begin(),exposure.end());
            for(int d=0;d<classes;d++)
                theta[d]=(demand[d]+theta[d]*(bound-exposure[d]))/(classes+bound);
        }
        assert(abs(accumulate(theta.begin(),theta.end(),0.)-1.)<1e-7);
    }

    void run(int test,int iterations) {
        train_base(test);
        for(int it=0;it<=iterations;it++){
            prepare();
            double logp=0;
            int units=0;
            for(auto &row:data) if(row.fold!=test) {
                logp+=score(row,it!=iterations);
                units+=row.x.size();
            }
            if(it==iterations || it%5==0) {
                double pred=0;
                int size=0;
                map<int,double> folio;
                map<int,int> width;
                for(auto &row:data) if(row.fold==test) {
                    double p=score(row,false);
                    pred+=p;
                    size+=row.x.size();
                    folio[row.folio]+=p;
                    width[row.folio]+=row.x.size();
                }
                cout<<"step "<<it<<" "<<units<<" "<<-logp/units<<" "<<size<<" "<<-pred/size<<" "<<noise<<endl;
                if(it==iterations){
                    for(auto [f,p]:folio) cout<<"folio "<<f<<" "<<width[f]<<" "<<p<<"\n";
                    cout<<"weights";
                    for(double p:theta) cout<<" "<<p;
                    cout<<endl;
                }
            }
            if(it<iterations) update();
        }
    }
};

#ifndef FLOW_LIBRARY
int main(int argc,char **argv){
    if(argc!=5){cerr<<"flow test_fold iterations reset_after_each_step classes < graph\n";return 1;}
    cout<<setprecision(12);
    Model model(stoi(argv[3]),stoi(argv[4]));
    model.run(stoi(argv[1]),stoi(argv[2]));
}
#endif
