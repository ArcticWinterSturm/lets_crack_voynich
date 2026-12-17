// Exact binary partition of previous-unit groups. At most one extra
// overloaded level below the root, checked by the Python caller.
#include <algorithm>
#include <functional>
#include <cstdint>

namespace {
constexpr int N=64;
struct Solver {
    int groups, nodes, best=1000000;
    const int *links,*data;
    uint64_t winner=0;
    int side[2][4*N]{};
    int remaining[65][4*N]{};
    static int lost(const int *x){
        int a[N], used=0;
        for(int j=0;j<N;++j) if(x[j]) a[used++]=x[j];
        if(used<=17) return 0;
        std::nth_element(a,a+17,a+used,std::greater<int>());
        int sum=0;
        for(int j=17;j<used;++j) sum+=a[j];
        return sum;
    }
    int cost(int s) const {
        int row[N];
        std::copy_n(side[s],N,row);
        int n=0;
        for(int j=1;j<nodes;++j){
            int d=lost(side[s]+j*N);
            row[links[j]]-=d;
            n+=d;
        }
        return n+lost(row);
    }
    void adjust(int i,int s,int sign){
        for(int j=0;j<nodes*N;++j) side[s][j]+=sign*data[i*nodes*N+j];
    }
    // A group can be put on side s for free if every one of its
    // edges is guaranteed a slot even after any subset of the suffix.
    // The usable weight of a root branch can only grow.
    bool secure(int i,int s) const {
        for(int node=nodes-1;node>=0;--node){
            const int *base=side[s]+N*node;
            const int *tail=remaining[i]+N*node;
            const int *add=data+(i*nodes+node)*N;
            int minimum=1000000, active=0;
            for(int j=0;j<N;++j) if(add[j]){
                int usable=base[j];
                if(node==0) for(int b=1;b<nodes;++b)
                    if(links[b]==j) usable-=lost(side[s]+b*N);
                minimum=std::min(minimum,usable+1);
                ++active;
            }
            if(!active)continue;
            int count=0;
            for(int j=0;j<N;++j) if(base[j]+tail[j]>=minimum)++count;
            if(count>17)return false;
        }
        return true;
    }
    void search(int i,uint64_t m,int a,int b){
        if(a+b>=best) return;
        if(i==groups){ best=a+b;winner=m;return; }
        if(i>2){
            for(int s=0;s<2;++s) if(secure(i,s)){
                adjust(i,s,1);
                search(i+1,m|(uint64_t(s)<<i),a,b);
                adjust(i,s,-1);
                return;
            }
        }
        // Exchanging all labels leaves the best score unchanged.
        for(int s=0;s<=(i!=0);++s){
            adjust(i,s,1);
            search(i+1,m|(uint64_t(s)<<i),s?a:cost(0),s?cost(1):b);
            adjust(i,s,-1);
        }
    }
};
}
extern "C" int partition_cues(int groups,int nodes,const int *links,const int *data,uint64_t *winner){
    Solver s;
    s.groups=groups;s.nodes=nodes;s.links=links;s.data=data;
    for(int i=groups-1;i>=0;--i)for(int j=0;j<nodes*N;++j)
        s.remaining[i][j]=s.remaining[i+1][j]+data[i*nodes*N+j];
    s.search(0,0,0,0);
    *winner=s.winner;
    return s.best;
}
