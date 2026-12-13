#include <algorithm>
#include <array>
#include <cmath>
#include <numeric>
#include <random>
#include <vector>
using namespace std;
struct Edge { int i, a, b, c; };
static int mod(int x){ return (x%17+17)%17; }
extern "C" double fit(int n,int width,const int *x,const int *start,const double *cost,int *best,int trials,int seed){
    mt19937 rng(seed);
    vector<int> variables,previous(n),prev2(n);
    vector<vector<Edge>> touched(width);
    for(int i=0;i<n;++i){
        previous[i]=start[i]?n:i-1;
        prev2[i]=start[i]||start[i-1]?n:i-2;
    }
    for(int j=0;j<width;++j){
        auto at=[&](int i){return i==n?0:x[i*width+j];};
        for(int i=0;i<n;++i){
            int a=at(prev2[i]), b=at(previous[i]),c=at(i);
            if(a||b||c)touched[j].push_back({i,a,b,c});
        }
        if(!touched[j].empty())variables.push_back(j);
    }
    vector<int> y(n+1),key(width);
    double top=-1e99;
    for(int rep=0;rep<trials;++rep){
        fill(key.begin(),key.end(),0);
        for(int j:variables)if(rep%3!=0 || rng()%4==0)key[j]=rng()%17;
        fill(y.begin(),y.end(),0);
        y[n]=17;
        for(int i=0;i<n;++i)y[i]=mod(inner_product(key.begin(),key.end(),x+i*width,0));
        for(int sweep=0;sweep<12;++sweep){
            shuffle(variables.begin(),variables.end(),rng);
            int moves=0;
            for(int j:variables){
                double score[17]={};
                for(auto e:touched[j]){
                    int a=y[prev2[e.i]],b=y[previous[e.i]],c=y[e.i];
                    for(int t=0;t<17;++t){
                        score[t]+=cost[(a*18+b)*17+c];
                        if(e.a)a=mod(a+e.a);
                        if(e.b)b=mod(b+e.b);
                        c=mod(c+e.c);
                    }
                }
                int t=max_element(score,score+17)-score;
                if(t && score[t]>score[0]+1e-8){
                    for(auto e:touched[j])y[e.i]=mod(y[e.i]+t*e.c);
                    key[j]=mod(key[j]+t);
                    ++moves;
                }
            }
            if(!moves)break;
        }
        double score=0;
        for(int i=0;i<n;++i)score+=cost[(y[prev2[i]]*18+y[previous[i]])*17+y[i]];
        if(score>top){top=score;copy(key.begin(),key.end(),best);}
    }
    return top;
}
