// I525: arbitrary initial state and destination, then the 1234 cycle.
// The position set distinguishes an impossible window from a schedule failure.
#include <cassert>
#include <fstream>
#include <vector>
#include <string>
#include <unordered_map>
#include <cstdint>
using namespace std;
using P=unsigned __int128;
const P ALL=(P(1)<<68)-1;
struct Edge { int t,d; string z; };
struct Support { bool free=false; P positions=0; };
vector<Edge> g[136][26],heads;
P allowed[68];
struct Row { bool ready=false; Support value; };
unordered_map<string,vector<Row>> memo;
unordered_map<string,int> scores;

extern "C" int prepare(const char *file){
    ifstream f(file);
    int n;f>>n;
    if(!f || n!=16258)return 0;
    for(int i=0;i<n;i++){
        int s,t,d;string z;
        f>>s>>t>>d>>z;
        assert(f&&z[0]>='a'&&z[0]<='z'&&z.find('q',1)==string::npos);
        g[s][z[0]-'a'].push_back({t,d,z});
        if(z[0]=='q')heads.push_back({t,d,z});
    }
    for(int x=0;x<68;x++)for(int d=0;d<68;d++)
        if((x+d)%68/17==(x/17+1)%4)allowed[d]|=P(1)<<x;
    return n;
}
Support solve(int s,const string& w){
    if(w.empty())return {true,ALL};
    auto& rows=memo[w];
    if(rows.empty())rows.resize(136);
    auto& row=rows[s];
    if(row.ready)return row.value;
    row.ready=true;
    for(auto& e:g[s][w[0]-'a']){
        int k=min(w.size(),e.z.size());
        if(w.compare(0,k,e.z,0,k))continue;
        auto a=solve(e.t,w.substr(k));
        if(!a.free)continue;
        row.value.free=true;
        row.value.positions|=allowed[e.d]&((a.positions>>e.d)|(a.positions<<(68-e.d)));
        if(row.value.positions==ALL)break;
    }
    return row.value;
}
int evaluate(const string& w){
    auto old=scores.find(w);
    if(old!=scores.end())return old->second;
    if(memo.size()>12000)memo.clear();
    int result=0;
    for(auto& e:heads){
        int k=min(w.size(),e.z.size());
        if(w.compare(0,k,e.z,0,k))continue;
        auto a=solve(e.t,w.substr(k));
        if(a.free)result=1;
        if(a.positions){result=2;break;}
    }
    return scores[w]=result;
}
extern "C" void compute(const char *joined,int *out){
    string text(joined);
    int start=0;
    while(start<int(text.size())){
        auto end=text.find('|',start);
        int stop=(end==string::npos ? text.size() : end);
        for(int i=start;i+7<=stop;i++)if(text[i]=='q'){
            int k=evaluate(text.substr(i,7));
            out[0]++;out[1]+=(k>0);out[2]+=(k==2);
        }
        start=stop+1;
    }
}
