// Weighted joint count with checkpoints for reconstructing a maximizing path.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

using namespace std;
constexpr int S = 136, K = 13, N = K*S, B = 2048;
constexpr int64_t LOW = -(1LL<<60);
const string pref[K] = {"","q","qo","qok","qoke","qoked","qokee","qokeed","qot","qote","qoted","qotee","qoteed"};
const string forms[8] = {"qokey","qokedy","qokeey","qokeedy","qotey","qotedy","qoteey","qoteedy"};
struct Edge { int t,len,action,hit; int64_t weight; };
struct Row { int n = 0; Edge e[8]; };
Row m[17][N];
struct State { int64_t score = LOW; int size = 0; };
struct Layer {
    State val[N];
    int list[N], n=0;
    void put(int t, int64_t v, int len, int* back, int code){
        State& old = val[t];
        if(v>old.score || (v==old.score && len<old.size)){
            if(old.score==LOW)list[n++]=t;
            old={v,len};
            if(back)back[t]=code;
        }
    }
};

int64_t prices[9];
bool controlled = false;

Layer advance_block(const Layer& initial, const string& seq, int start, int end, int* trace){
    Layer u=initial,v;
    Layer *in=&u, *out=&v;
    for(int j=start;j<end;j++){
        int d=seq[j]-'A';
        int* back=trace?trace+N*(j-start):nullptr;
        for(int i=0;i<in->n;i++){
            int s=in->list[i];
            auto old=in->val[s];
            in->val[s].score=LOW;
            for(int h=(j?d:0);h<=(j?d:16);h++){
                const auto& row=m[h][s];
                for(int k=0;k<row.n;k++){
                    const auto& e=row.e[k];
                    out->put(e.t,old.score+(controlled?prices[e.hit]-e.len:e.weight),old.size+e.len,back,s*136+e.action);
                }
            }
        }
        in->n=0;
        swap(in,out);
    }
    return *in;
}

int main(){
    ios::sync_with_stdio(false);
    int edges, den, num, wt[4];
    cin>>edges>>den>>num;
    for(int& w:wt)cin>>w;
    int window=0, goals[8]={};
    controlled=num<0;
    if(controlled){
        cin>>window;
        for(int& v:goals)cin>>v;
        assert(window>0 && window<=B);
    }
    for(int i=0;i<edges;i++){
        int s,t,d;
        string w;
        cin>>s>>t>>d>>w;
        for(int p=0;p<(controlled?K:8);p++){
            string z=pref[p]+w;
            int hits=0,hit=8;
            for(int fi=0;fi<(controlled?8:4);fi++){
                const auto& f=forms[fi];
                for(auto j=z.find(f);j!=string::npos;j=z.find(f,j+1)){
                    assert(hit==8);
                    hit=fi;
                    if(!controlled)hits+=wt[fi];
                }
            }
            int q=0;
            for(int a=1;a<(controlled?K:8);a++){
                int len=pref[a].size();
                if(int(z.size())>=len && z.compare(z.size()-len,len,pref[a])==0 && pref[a].size()>pref[q].size())q=a;
            }
            Row& row=m[d%17][s+p*S];
            assert(row.n<8);
            int length=w.size();
            row.e[row.n++]={t+q*S,length,2*d+t%2,hit,int64_t(den)*hits-int64_t(num)*length};
        }
    }
    string seq;
    while(cin>>seq){
        if(controlled){
            // Carry the actual terminal state across windows, including the unfinished prefix.
            int n=seq.size(), startState=-1, first=-1, size=0, count[8]={};
            string choices(n,'?');
            vector<int> trace(window*N);
            Layer in;
            for(int s=0;s<S;s++)in.put(s,0,0,nullptr,0);
            for(int i=0;i<n;i+=window){
                int end=min(n,i+window);
                for(int f=0;f<8;f++){
                    int64_t deficit=int64_t(size+end-i)*goals[f]-int64_t(count[f])*den;
                    prices[f]=deficit>0 ? 32+min<int64_t>(deficit/den,64) : -8;
                }
                auto result=advance_block(in,seq,i,end,trace.data());
                int final=-1;
                State best;
                for(int j=0;j<result.n;j++){
                    int t=result.list[j];
                    auto v=result.val[t];
                    if(v.score>best.score || (v.score==best.score && v.size<best.size)){
                        best=v;
                        final=t;
                    }
                }
                assert(final>=0);
                int t=final;
                for(int j=end-1;j>=i;j--){
                    int code=trace[(j-i)*N+t];
                    int action=code%136, d=action/2, prev=code/136;
                    const Row& row=m[d%17][prev];
                    int found=0;
                    for(int z=0;z<row.n;z++){
                        const auto& e=row.e[z];
                        if(e.t==t && e.action==action){
                            if(e.hit<8)count[e.hit]++;
                            found++;
                        }
                    }
                    assert(found==1);
                    choices[j]='0'+2*(d/17)+action%2;
                    if(j==0)first=d%17;
                    else assert(d%17==seq[j]-'A');
                    t=prev;
                }
                if(!i)startState=t;
                else assert(in.n==1 && t==in.list[0]);
                size+=best.size;
                in=Layer{};
                in.put(final,0,0,nullptr,0);
            }
            cout<<0<<" "<<size<<" "<<startState<<" "<<first<<" "<<choices;
            for(int v:count)cout<<" "<<v;
            cout<<"\n"<<flush;
            continue;
        }
        vector<Layer> checkpoints(1);
        for(int s=0;s<S;s++)checkpoints[0].put(s,0,0,nullptr,0);
        int n=seq.size();
        for(int i=0;i<n;i+=B){
            auto next=advance_block(checkpoints.back(),seq,i,min(n,i+B),nullptr);
            checkpoints.push_back(next);
        }
        State best;
        int t=-1;
        for(int i=0;i<N;i++){
            auto item=checkpoints.back().val[i];
            if(item.score>best.score || (item.score==best.score && item.size<best.size)){
                best=item;
                t=i;
            }
        }
        assert(t>=0 && best.score>LOW);
        vector<int> trace(B*N);
        string choices(n,'?');
        int first=-1;
        for(int i=int(checkpoints.size())-2;i>=0;i--){
            int start=i*B,end=min(n,start+B);
            auto checked=advance_block(checkpoints[i],seq,start,end,trace.data());
            assert(checked.val[t].score==checkpoints[i+1].val[t].score);
            for(int j=end-1;j>=start;j--){
                int code=trace[(j-start)*N+t];
                int action=code%136;
                t=code/136;
                int d=action/2;
                choices[j]='0'+2*(d/17)+action%2;
                if(j==0)first=d%17;
                else assert(d%17==seq[j]-'A');
            }
        }
        assert(t<S);
        cout<<best.score<<" "<<best.size<<" "<<t<<" "<<first<<" "<<choices<<"\n"<<flush;
    }
}
