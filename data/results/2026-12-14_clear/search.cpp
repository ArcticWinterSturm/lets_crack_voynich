// Fit a deterministic wheel policy to aggregate class transitions.
// Each input letter fixes a residue. The table can only prioritize legal actions.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <iomanip>
#include <random>
#include <stdexcept>
#include <string>
#include <vector>

using namespace std;
constexpr int K = 11, S = 136, A = 17;
using counts = array<int, K*K>;
using rule = array<int, A*2>;
struct emission {
    uint8_t end=0, len=0;
    uint8_t glyphs[14]={};
};
struct wheel {
    emission table[S][A][8];
    void read() {
        for(int s=0; s<S; ++s) for(int x=0;x<A;++x){
            emission raw[8];
            bool any=false;
            for(auto& e: raw){
                int t; string w;
                if(!(cin>>t>>w)) throw runtime_error("short input");
                if(t<0)continue;
                if(t>=S || w.size()>14 || w.empty()) throw runtime_error("bad edge");
                any=true;
                e.end=t; e.len=w.size();
                for(int i=0;i<e.len;i++){
                    if(w[i]<'A'||w[i]>='A'+K)throw runtime_error("bad class");
                    e.glyphs[i]=w[i]-'A';
                }
            }
            if(!any)throw runtime_error("unwritable input");
            for(int j=0;j<8;++j){
                int z=j;
                while(!raw[z].len)z=(z+1)%8;
                table[s][x][j]=raw[z];
            }
        }
    }
    counts replay(const string& seq,const rule& policy) const {
        counts c{};
        int s=1, prev=-1;
        for(char symbol:seq){
            int x=symbol-'A';
            auto& e=table[s][x][policy[(s%2)*A+x]];
            for(int i=0;i<e.len;i++){
                int y=e.glyphs[i];
                if(prev>=0 && (prev!=y || (y!=4 && y!=7)))c[K*prev+y]++;
                prev=y;
            }
            s=e.end;
        }
        return c;
    }
};
bool core = false;
bool active(int i){return !core || (i!=4 && i!=7);}
double loss(const counts& actual,const counts& predicted){
    double total=0,bits=0;
    for(int i=0;i<K;++i){
        if(!active(i))continue;
        int k=core ? 9 : K;
        double n=0;
        for(int j=0;j<K;++j)if(active(j))n+=predicted[K*i+j];
        for(int j=0;j<K;++j){
            if(!active(j))continue;
            int z=K*i+j;
            double p=n ? 0.99*predicted[z]/n+0.01/k : 1.0/k;
            bits-=actual[z]*log2(p);
            total+=actual[z];
        }
    }
    return bits/total;
}
rule random_rule(mt19937& rng){
    rule p;
    for(auto& v:p)v=rng()%8;
    return p;
}
double uniform01(mt19937& rng){
    return (double(rng())+0.5)/4294967296.0;
}
rule fit(const wheel& w,const string& train,const counts& target,int seed,int budget){
    mt19937 rng(seed);
    rule best{};
    double low=1e9;
    for(int restart=0;restart<2;++restart){
        rule p=random_rule(rng);
        auto evaluate=[&](const rule& v){
            double score=loss(target,w.replay(train,v));
            if(score<low){low=score;best=v;}
            return score;
        };
        double current=evaluate(p);
        for(int it=0;it<budget;++it){
            double temp=0.024*pow(0.00015/0.024,double(it)/(budget-1));
            int j=rng()%p.size(), old=p[j];
            p[j]=(old+1+rng()%7)%8;
            double trial=evaluate(p);
            if(trial-current < -temp*log(uniform01(rng)))current=trial;
            else p[j]=old;
        }
    }
    return best;
}
int main(){
    cout<<fixed<<setprecision(9);
    wheel w;
    int fold,budget,number;
    if(!(cin>>fold>>budget>>number>>core))return 2;
    string train[2],test[2];
    for(int m=0;m<2;++m)cin>>train[m]>>test[m];
    counts data[2][2];
    for(auto& c:data[0])for(auto& x:c) cin>>x;
    rule planted;
    for(int& x:planted)cin>>x;
    for(int z=0;z<number;++z){
        w.read();
        if(!z){
            data[1][0]=w.replay(train[0],planted);
            data[1][1]=w.replay(test[0],planted);
        }
        for(int control=0;control<2;++control)for(int mode=0;mode<2;++mode){
            rule p=fit(w,train[mode],data[control][0],15000+fold,budget);
            cout<<fold<<" "<<z<<" "<<control<<" "<<mode<<" ";
            for(auto x:p)cout<<x;
            cout<<" "<<loss(data[control][0],w.replay(train[mode],p))
                <<" "<<loss(data[control][1],w.replay(test[mode],p))<<"\n";
        }
    }
}
