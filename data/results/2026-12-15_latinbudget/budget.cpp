// Multiplicative Bellman bound under one or two preannounced differences.
// Input is the table-only I523 model for (15,52), with the tee memory.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <limits>
#include <string>
#include <vector>
using namespace std;
using U=uint64_t;
using Wide=unsigned __int128;
constexpr U SCALE=1000000000000ULL;
constexpr U HEADROOM=numeric_limits<U>::max()/64;
constexpr int K=17;
struct Word { string x; vector<int> next,clip; };
struct Edge { int t,id; };
struct Step { int to,len; bool hit; };
struct Model {
    int m;
    vector<Word> words;
    vector<vector<Edge>> actions;
    vector<vector<Step>> trans;
    Model():actions(136*K){
        int w,e;cin>>m>>w>>e;
        assert(m==4);
        vector<int> active(m);
        for(int& v:active) cin>>v;
        words.resize(w);
        for(auto& u:words){
            cin>>u.x;
            assert(u.x.size()>=1&&u.x.size()<=9);
            u.next.resize(m);u.clip.resize(u.x.size());
            for(int& i:u.next)cin>>i;
            for(int& i:u.clip)cin>>i;
        }
        for(int i=0;i<e;i++){
            int s,t,d,id;cin>>s>>t>>d>>id;
            actions[s*K+d].push_back({t,id});
        }
        assert(cin);
        trans.resize(136*m*K);
        for(int s=0;s<136;s++)for(int q=0;q<m;q++)for(int d=0;d<K;d++){
            auto& row=actions[s*K+d];
            assert(!row.empty()&&row.size()<=8);
            for(auto& e:row){
                auto& w=words[e.id];
                trans[(s*m+q)*K+d].push_back({e.t*m+w.next[q],int(w.x.size()),active[q]&&w.x=="e"});
            }
        }
    }
};

// Input sum already has factor 5 for a hit or 4 for a miss.
U weighted(U sum,int d,int n){
    U a=d==11?1000000000000ULL:1001;
    U b=d==11?(1001ULL*1001*1001*1001):1000;
    Wide den=Wide(b)*4*n;
    Wide z=(Wide(a)*sum+den-1)/den;
    assert(z<HEADROOM);
    return U(z);
}

template<int P> vector<U> run(const Model& model){
    using Row=array<U,P>;
    vector<vector<Row>> dp(10,vector<Row>(136*model.m));
    for(auto& row:dp[0])row.fill(SCALE);
    vector<U> out(112,SCALE);
    for(int n=1;n<=111;n++){
        auto& current=dp[n%10];
        for(int i=0;i<int(model.trans.size());i++){
            auto& moves=model.trans[i];
            Row sum{};
            for(auto& e:moves){
                auto& v=dp[max(0,n-e.len)%10][e.to];
                U factor=e.hit?5:4;
                for(int j=0;j<P;j++)sum[j]+=factor*v[j];
            }
            // With delay two, j indexes (next input, input after next).
            // Maximize over the latter after the edge values have been summed.
            for(int j=0;j<P;j+=K){
                U peak=*max_element(sum.begin()+j,sum.begin()+j+K);
                current[i/K][(i%K)*(P/K)+j/K]=weighted(peak,i%K,moves.size());
            }
        }
        U best=0;
        for(int i=0;i<int(model.actions.size());i++){
            auto& moves=model.actions[i];
            Row sum{};
            for(auto& e:moves){
                auto& w=model.words[e.id];
                Row clip{};
                for(int k=0;k<int(w.x.size());k++){
                    int rest=max(0,n-int(w.x.size())+k);
                    auto& v=dp[rest%10][e.t*model.m+w.clip[k]];
                    for(int j=0;j<P;j++)clip[j]=max(clip[j],v[j]);
                }
                for(int j=0;j<P;j++)sum[j]+=4*clip[j];
            }
            best=max(best,weighted(*max_element(sum.begin(),sum.end()),i%K,moves.size()));
        }
        out[n]=best;
    }
    return out;
}

int main(){
    Model model;
    auto first=run<K>(model);
    auto second=run<K*K>(model);
    cout<<"length\tone\ttwo\n";
    for(int n=1;n<=111;n++){
        assert(second[n]<=first[n]);
        cout<<n<<'\t'<<first[n]<<'\t'<<second[n]<<'\n';
    }
}
