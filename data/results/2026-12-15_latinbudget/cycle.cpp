// Maximum weight directed Hamiltonian cycle, using vertex zero as the origin.
#include <algorithm>
#include <cassert>
#include <vector>
using namespace std;

extern "C" int cycle(const int* w,int n,int* out){
    assert(n>=2 && n<=17);
    int end=1<<(n-1);
    vector<int> f(n*end,-1);
    vector<int> prev(n*end,-1);
    for(int j=1;j<n;j++){
        int id=n*(1<<(j-1))+j;
        f[id]=w[j];prev[id]=0;
    }
    for(int set=1;set<end;set++){
        for(int i=set;i;i&=i-1){
            int last=1+__builtin_ctz(i);
            int before=set^(1<<(last-1));
            if(!before) continue;
            int id=n*set+last;
            for(int j=before;j;j&=j-1){
                int first=1+__builtin_ctz(j);
                int v=f[n*before+first]+w[n*first+last];
                if(v>f[id]){f[id]=v;prev[id]=first;}
            }
        }
    }
    int best=-1,last=-1,mask=end-1;
    for(int i=1;i<n;i++){
        int v=f[n*mask+i]+w[n*i];
        if(v>best){best=v;last=i;}
    }
    for(int j=n-1;j>=1;j--){
        out[j]=last;
        int k=prev[n*mask+last];
        mask^=1<<(last-1);last=k;
    }
    assert(mask==0&&last==0);out[0]=0;
    return best;
}
