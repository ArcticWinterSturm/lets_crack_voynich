#include <algorithm>
#include <vector>
#include <cmath>
using namespace std;
extern "C" void scores(int n,const int *x,const int *start,const double *cost,double *out){
    vector<int> y(n);
    for(int key=0;key<4913;++key){
        int e=key/289,o=(key/17)%17,dy=key%17;
        for(int i=0;i<n;++i){
            const int *v=x+4*i;
            y[i]=(v[0]+v[1]*e+v[2]*o+v[3]*dy+1700)%17;
        }
        for(int z=0;z<17;++z){
            int a=17,b=17;
            double sum=0;
            for(int i=0;i<n;++i){
                if(start[i])a=b=17;
                int c=(y[i]+z)%17;
                sum+=cost[(a*18+b)*17+c];
                a=b;b=c;
            }
            out[key*17+z]=sum/n;
        }
    }
}
