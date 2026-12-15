// Reachable successor maps for each of the 68 absolute input positions.
// Bit m encodes the four successors as base-four digits, quadrant one first.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <vector>
using namespace std;
using U=uint64_t;
struct Bits{
    U w[4]{};
    void put(int m){ w[m/64]|=U(1)<<(m%64); }
    void join(const Bits& a){for(int i=0;i<4;i++)w[i]|=a.w[i];}
    void extend(const Bits& a,const Bits& b){for(int i=0;i<4;i++)w[i]|=a.w[i]&b.w[i];}
};
struct End { Bits any; array<Bits,68> from; };
struct Edge { int t,d; string z; };
Bits admits[4][4];
struct Row { int id=0; bool ready=false; };
struct Suffix {
    array<Row,136> at{};
    string text;
    array<Suffix*,7> next{};
};
struct Reader{
    vector<Edge> edges[136][26];
    set<pair<string,int>> heads;
    map<string,Suffix> memo;
    vector<End> nodes;
    Reader(istream& f) {
        int n; f>>n;
        while(n--){
            int s,t,d;string z;
            f>>s>>t>>d>>z;
            assert(f && z.size()>0 && z[0]>='a' && z[0]<='z');
            if(z[0]=='q')heads.emplace(z,t);
            edges[s][z[0]-'a'].push_back({t,d,z});
        }
        nodes.reserve(36000);
        nodes.emplace_back(); // 0 is an unreadable suffix
    }
    Suffix* index_of(const string& text) {
        auto& a=memo[text];
        if(a.text.empty()){
            a.text=text;
            for(int i=1;i<int(text.size());++i)a.next[i]=index_of(text.substr(i));
        }
        return &a;
    }
    int solve(int s,Suffix* suffix) {
        auto& row=suffix->at[s];
        auto& text=suffix->text;
        if(row.ready)return row.id;
        row.ready=true;
        for(auto& e:edges[s][text[0]-'a']){
            int k=min(text.size(),e.z.size());
            if(text.compare(0,k,e.z,0,k))continue;
            bool last=(k==int(text.size()));
            int child=last?0:solve(e.t,suffix->next[k]);
            if(!last && !child)continue;
            if(!row.id){
                row.id=nodes.size();
                nodes.emplace_back();
            }
            auto& target=nodes[row.id];
            auto& after=nodes[child];
            for(int q=0;q<4;q++){
                int split=17-e.d%17;
                int dest=(q+e.d/17)%4;
                for(int part=0;part<2;part++){
                    int lo=part?split:0, hi=part?17:split;
                    int j=(dest+part)%4;
                    auto& a=admits[q][j];
                    if(last){
                        for(int i=lo;i<hi;i++)target.from[17*q+i].join(a);
                    }else{
                        int off=17*j+(part?-split:17-split);
                        for(int i=lo;i<hi;i++)target.from[17*q+i].extend(a,after.from[off+i]);
                    }
                }
            }
        }
        if(row.id)for(auto& x:nodes[row.id].from)nodes[row.id].any.join(x);
        return row.id;
    }
    void score(const string& w,ostream& out){
        assert(w.size()==7&&w[0]=='q');
        Bits ans;
        bool free=false;
        auto prefix=index_of(w.substr(1));
        for(auto& h:heads){
            auto& z=h.first;
            int k=min(w.size(),z.size());
            if(w.compare(0,k,z,0,k)) continue;
            if(k==7){
                free=true;
                for(auto& x:ans.w)x=~U(0);
                break;
            }
            int j=solve(h.second,k==1?prefix:prefix->next[k-1]);
            if(j){
                free=true;
                ans.join(nodes[j].any);
            }
        }
        out<<free<<' ';
        for(int i=3;i>=0;i--)out<<hex<<setw(16)<<setfill('0')<<ans.w[i];
        out<<dec<<'\n';
        if(nodes.size()>34000){
            nodes.resize(1);
            memo.clear();
        }
    }
};
int main(int argc,char**argv){
    assert(argc==4);
    for(int m=0;m<256;m++) for(int i=0;i<4;i++)
        admits[i][m>>(2*i)&3].put(m);
    string root=string(argv[1])+"/";
    ifstream f(root+"types");
    vector<string> words;
    string s;
    while(f>>s)words.push_back(s);
    assert(words.size()==3332);
    for(int j=stoi(argv[2]);j<=stoi(argv[3]);j++){
        ifstream g(root+to_string(j)+".edges");
        assert(g);
        Reader reader(g);
        ofstream out(root+to_string(j)+".fits");
        for(auto& w:words)reader.score(w,out);
        assert(out);
    }
}
