// Backward reachability. Each bit is one fixed assignment of four spellings.
// No choices at other outer slots change. A successful suffix also supplies the
// minimum number of visits under a separate oracle that can choose on each move.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
struct Bits{
    uint64_t w[4]{};
    void set(int j){w[j/64]|=uint64_t(1)<<(j%64);}
    void add(const Bits& b){for(int i=0;i<4;i++)w[i]|=b.w[i];}
    void extend(const Bits& b,const Bits& mask){for(int i=0;i<4;i++)w[i]|=b.w[i]&mask.w[i];}
    string hexstr()const{
        ostringstream s;
        for(int i=3;i>=0;i--)s<<hex<<setw(16)<<setfill('0')<<w[i];
        return s.str();
    }
};
Bits allow[4][4];
const int NONE=100000;
struct State{
    array<Bits,68> q;
    Bits r;
    int literal=NONE,flex=NONE;
    void append(const State& child,int s,int t,int d,int opt){
        if(child.flex==NONE)return;
        if(opt<0){
            literal=min(literal,child.literal);
            flex=min(flex,child.flex);
            r.add(child.r);
            for(int x=0;x<68;x++)q[x].add(child.q[(x+d)%68]);
        }else{
            if(opt==0||opt==2)literal=min(literal,child.literal+1);
            flex=min(flex,child.flex+1);
            r.extend(child.r,allow[2*(s%2)+t%2][opt]);
            for(int x=0;x<68;x++){
                int y=(x+d)%68;
                q[x].extend(child.q[y],allow[y/17][opt]);
            }
        }
    }
};
struct Edge{int s,t,d,opt;string z;};
vector<Edge> by[136][26],lefts[26];
State full,empty_state;
struct Solver{
    string text;
    vector<array<int,136>> memo;
    vector<State> states;
    explicit Solver(string w):text(w),memo(w.size()){states.reserve(512);}
    int match(int i,const Edge& e){
        int n=min(text.size()-i,e.z.size());
        return text.compare(i,n,e.z,0,n)?-1:i+n;
    }
    const State& solve(int s,int i){
        if(i==int(text.size()))return full;
        int& idx=memo[i][s];
        if(idx==0){
            idx=-1;
            State a;
            for(const auto& e:by[s][text[i]-'a']){
                int j=match(i,e);
                if(j<0)continue;
                a.append(solve(e.t,j),s,e.t,e.d,e.opt);
                if(a.flex==0)break;
            }
            if(a.flex==0)idx=-2;
            else if(a.flex!=NONE){
                states.push_back(a);
                idx=states.size();
            }
        }
        if(idx==-2)return full;
        if(idx==-1)return empty_state;
        return states[idx-1];
    }
    void run(){
        State root;
        for(auto& e:lefts[text[0]-'a']){
            int j=match(0,e);
            if(j<0)continue;
            root.append(solve(e.t,j),e.s,e.t,e.d,e.opt);
            if(root.flex==0)break;
        }
        Bits result;
        for(auto& a:root.q)result.add(a);
        cout<<(root.literal==NONE?-1:root.literal)<<'\t'<<(root.flex==NONE?-1:root.flex)<<'\t'
            <<result.hexstr()<<'\t'<<root.r.hexstr()<<'\n';
    }
};
int main(){
    for(int v=0;v<256;v++){
        for(int k=0;k<4;k++)allow[k][(v>>(2*k))&3].set(v);
        full.r.set(v);
    }
    full.literal=full.flex=0;
    for(auto& a:full.q)a=full.r;
    int n,m;cin>>n>>m;
    string heads[4]={"d","air","aiir","aiiir"};
    while(n--){
        int s,t,d,b;string w;
        cin>>s>>t>>d>>w>>b;
        for(int h=0;h<(b?4:1);h++){
            string z=b?heads[h]+w.substr(1):w;
            by[s][z[0]-'a'].push_back({s,t,d,b?h:-1,z});
            for(int i=0;i<int(z.size());i++)lefts[z[i]-'a'].push_back({s,t,d,b?h:-1,z.substr(i)});
        }
    }
    cout<<"key\tpanel\tliteral_visits\tflex_visits\tQ\tR\n";
    while(m--){
        string key,panel,w;
        cin>>key>>panel>>w;
        assert(cin && w.size()>=12);
        cout<<key<<'\t'<<panel<<'\t';
        Solver(w).run();
    }
}
