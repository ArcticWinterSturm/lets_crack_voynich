// Maximize the signed surplus of two literal spelling counts over a reference rate.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
constexpr int S = 136, K = 7, N = S*K;
constexpr int64_t LOW = -(1LL<<60);
const string pref = "qokeed";
const string forms[] = {"qokeey","qokeedy"};

struct Edge { int t,len; int64_t weight; };
struct Row { int n = 0; Edge e[8]; };
Row m[17][N];
struct State { int64_t score = LOW; int size = 0; };
struct Layer {
    State val[N];
    int list[N], n=0;
    void put(int t, int64_t v, int len) {
        State& old = val[t];
        if(v>old.score || (v==old.score && len<old.size)){
            if(old.score==LOW)list[n++]=t;
            old={v,len};
        }
    }
};

int main(){
    ios::sync_with_stdio(false);
    int edges, den, num, w0, w1;
    cin>>edges>>den>>num>>w0>>w1;
    for(int i=0;i<edges;i++){
        int s,t,d;
        string w;
        cin>>s>>t>>d>>w;
        for(int p=0;p<K;p++){
            string z=pref.substr(0,p)+w;
            int hits=0;
            for(int fi=0;fi<2;fi++){
                const auto& f=forms[fi];
                for(auto j=z.find(f);j!=string::npos;j=z.find(f,j+1))hits+=(fi?w1:w0);
            }
            int q=K-1;
            while(q && (int(z.size())<q || z.compare(z.size()-q,q,pref,0,q)))q--;
            Row& row=m[d%17][s+p*S];
            assert(row.n<8);
            int length=w.size();
            row.e[row.n++]={t+q*S,length, int64_t(den)*hits-int64_t(num)*length};
        }
    }
    string name, seq;
    int a, free_first;
    while(cin>>name>>seq>>a>>free_first){
        Layer u,v;
        Layer *in=&u, *out=&v;
        for(int s=0;s<S;s++)if(a<0||s==a)in->put(s,0,0);
        for(int j=0;j<int(seq.size());j++){
            int d=seq[j]-'A';
            for(int i=0;i<in->n;i++){
                int s=in->list[i];
                auto old=in->val[s];
                in->val[s].score=LOW;
                for(int h=(j==0 && free_first?0:d);h<=(j==0 && free_first?16:d);h++){
                    const auto& row=m[h][s];
                    for(int k=0;k<row.n;k++){
                        const auto& e=row.e[k];
                        out->put(e.t,old.score+e.weight,old.size+e.len);
                    }
                }
            }
            in->n=0;
            swap(in,out);
        }
        State best;
        for(auto item:in->val)if(item.score>best.score || (item.score==best.score && item.size<best.size))best=item;
        assert(best.score>LOW && best.size>=int(seq.size()));
        int64_t hits=(best.score+int64_t(best.size)*num)/den;
        cout<<name<<" "<<seq.size()<<" "<<best.score<<" "<<best.size<<" "<<hits<<"\n"<<flush;
    }
}
