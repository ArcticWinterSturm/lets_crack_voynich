// Upward-rounded bounds. Each output unit is 1e-9.
// One move of notice: the next action is chosen before the current draw.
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
constexpr U scale=1000000000;
constexpr int K=17;
struct Value {
    U mean=0, mgf=scale;
    void improve(const Value &x) {
        mean=max(mean,x.mean); mgf=max(mgf,x.mgf);
    }
    void add(const Value &x,bool hit) {
        mean+=x.mean+U(hit)*scale;
        mgf+=x.mgf<<int(hit);
    }
    void clear(){mean=mgf=0;}
    void average(U n){
        mean=(mean+n-1)/n;
        mgf=(mgf+n-1)/n;
    }
};
struct Future {
    Value free,notice[K];
    void clear(){free.clear();for(auto& x:notice)x.clear();}
    void add(const Future &x,bool hit){
        free.add(x.free,hit);
        for(int i=0;i<K;i++)notice[i].add(x.notice[i],hit);
    }
    void improve(const Future &x){
        free.improve(x.free);
        for(int i=0;i<K;i++)notice[i].improve(x.notice[i]);
    }
    Value best(){
        Value z;
        for(auto& x:notice)z.improve(x);
        return z;
    }
};
struct Word { string x; vector<int> next,clip; };
struct Edge { int t,id; };
struct Step { int to,len; bool hit; };
int main(){
    ios::sync_with_stdio(false);
    int m,w,e;
    cin>>m>>w>>e;
    vector<int> active(m);
    for(auto& h:active)cin>>h;
    vector<Word> words(w);
    for(auto& v:words){
        cin>>v.x;
        v.next.resize(m); v.clip.resize(v.x.size());
        for(int& i:v.next) cin>>i;
        for(int& i:v.clip) cin>>i;
        assert(v.x.size()>=1&&v.x.size()<=9);
    }
    vector<vector<Edge>> actions(136*K);
    for(int j=0;j<e;j++){
        int s,t,d,id; cin>>s>>t>>d>>id;
        actions[s*K+d].push_back({t,id});
    }
    assert(cin);
    int states=136*m;
    vector<vector<Step>> trans(states*K);
    for(int s=0;s<136;s++)for(int q=0;q<m;q++)for(int d=0;d<K;d++){
        auto& row=actions[s*K+d];
        assert(!row.empty()&&row.size()<=8);
        for(auto edge:row){
            auto& v=words[edge.id];
            trans[(s*m+q)*K+d].push_back({edge.t*m+v.next[q],int(v.x.size()),active[q]&&v.x=="e"});
        }
    }
    // A length-zero or overshot suffix contributes (0,1).
    vector<vector<Future>> dp(10,vector<Future>(states));
    for(int n=1;n<=111;n++){
        auto& now=dp[n%10];
        for(int s=0;s<states;s++){
            Future z;
            for(int d=0;d<K;d++){
                Future sum;sum.clear();
                auto& row=trans[s*K+d];
                for(auto& edge:row){
                    const auto& future=dp[max(n-edge.len,0)%10][edge.to];
                    sum.add(future,edge.hit);
                }
                sum.free.average(row.size());
                z.free.improve(sum.free);
                // Max before averaging: no choice may depend on the draw.
                Value choice{0,0};
                for(auto& v:sum.notice)choice.improve(v);
                choice.average(row.size());
                z.notice[d]=choice;
            }
            now[s]=z;
        }
        Value open,delayed;
        for(auto& row:actions){
            Future sum;sum.clear();
            for(auto& edge:row){
                auto& v=words[edge.id];
                Future best;
                for(int j=0;j<int(v.x.size());j++){
                    int rest=max(0,n-int(v.x.size())+j);
                    best.improve(dp[rest%10][edge.t*m+v.clip[j]]);
                }
                sum.add(best,false);
            }
            sum.free.average(row.size());
            open.improve(sum.free);
            Value choice{0,0};
            for(auto& v:sum.notice)choice.improve(v);
            choice.average(row.size());
            delayed.improve(choice);
        }
        // All future sums have <= 8 terms and at most one doubling
        // per term. Verify enough headroom before using this layer.
        U cap=numeric_limits<U>::max()/32;
        for(const auto& z:now){
            assert(z.free.mean<cap&&z.free.mgf<cap);
            for(auto& v:z.notice)assert(v.mean<cap&&v.mgf<cap);
        }
        assert(open.mean>=delayed.mean&&open.mgf>=delayed.mgf);
        cout<<n<<'\t'<<open.mean<<'\t'<<open.mgf<<'\t'<<delayed.mean<<'\t'<<delayed.mgf<<'\n';
    }
}
