// Build a trie of all substrings of emissions. The start and end masks
// allow clipped edge moves. A complete interior emission must propagate.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <set>
#include <string>
#include <vector>
using namespace std;

using Bits = array<uint64_t,3>;
bool any(const Bits& a){return a[0]|a[1]|a[2];}
bool hits(const Bits& a,const Bits& b){return (a[0]&b[0])|(a[1]&b[1])|(a[2]&b[2]);}
void add(Bits &a,const Bits& b){for(int i=0;i<3;i++) a[i]|=b[i];}
void put(Bits &a,int i){a[i/64]|=1ULL<<(i%64);}
struct Node {
    int next[26]{};
    Bits start{},end{},src{},dst{};
    int rel=-1;
};
struct Wheel {
    vector<Node> nodes{Node{}};
    vector<array<Bits,136>> rows;
    void edge(int s,int t,const string& w){
        if(w.empty()||w.find('@')!=string::npos) return;
        for(int i=0;i<int(w.size());i++){
            int v=0;
            for(int j=i;j<int(w.size());j++){
                int c=w[j]-'a';
                assert(c>=0&&c<26);
                if(!nodes[v].next[c]){
                    nodes[v].next[c]=nodes.size();
                    nodes.emplace_back();
                }
                v=nodes[v].next[c];
                Node& z=nodes[v];
                if(i==0) put(z.end,s);
                if(j+1==int(w.size())) {
                    put(z.start,t);
                    if(!i){
                        if(z.rel<0){z.rel=rows.size();rows.emplace_back();}
                        put(z.src,s);put(z.dst,t);put(rows[z.rel][s],t);
                    }
                }
            }
        }
    }
    void advance(const Node& z,const Bits& a,Bits& out)const{
        if(z.rel<0||!hits(a,z.src))return;
        Bits v{};
        for(int i=0;i<3;i++) v[i]=a[i]&z.src[i];
        if(v==z.src){add(out,z.dst);return;}
        for(int i=0;i<3;i++)
            for(auto q=v[i];q;q&=q-1) add(out,rows[z.rel][64*i+__builtin_ctzll(q)]);
    }
    // A window starting at i can extend to any point inside an initial
    // emission or to a clipped last move at a compatible internal boundary.
    int longest(const char* x,int n,Bits* f)const{
        int best=0,far=0;
        fill(f,f+n+1,Bits{});
        for(int i=0;i<=far&&i<n;i++){
            if(i&&!any(f[i])) continue;
            int v=0;
            for(int j=i;j<n;j++){
                v=nodes[v].next[x[j]-'a'];
                if(!v) break;
                const auto& z=nodes[v];
                if(!i||hits(f[i],z.end)){
                    if(j+1==n) return n;
                    best=max(best,j+1);
                }
                if(!i) add(f[j+1],z.start);
                else advance(z,f[i],f[j+1]);
                if(any(f[j+1])) far=max(far,j+1);
            }
        }
        return best;
    }
    void suffix(const char* x,int n,int* out)const{
        if(n<=0) return;
        vector<Bits> f(n+1);
        fill(out,out+n,0);
        int far=0;
        for(int i=0;i<n;i++){
            int stop=i+longest(x+i,n-i,f.data());
            for(int j=max(i,far);j<stop;j++)out[j]=j-i+1;
            far=max(far,stop);
            if(far==n)break;
        }
    }
};
Wheel model[4];
extern "C" void build(const char** items){
    string h[68],inner[2][68][2];
    for(auto& x:h)x=*items++;
    for(auto& r:inner)for(auto& cell:r)for(auto& x:cell)x=*items++;
    set<string> heads(h,h+68);
    Wheel base;
    for(int g=0;g<68;g++)for(int d=0;d<68;d++)for(int k=0;k<2;k++){
        int slot=(d+68-k*g)%68;
        for(auto& p:heads){
            string w=p+inner[k][slot][!p.empty()];
            if(k&&slot==11&&!p.empty())w+="e";
            base.edge(2*g,2*(k?d:(g+68-d)%68)+k,w);
        }
    }
    int index=0;
    for(int b:{33,37,52,65}){
        auto& rd=model[index++];
        rd=base;
        for(int g=0;g<68;g++)for(int d=0;d<68;d++)for(int k=0;k<2;k++){
            int pos=(d+g)%68,slot=(pos+68-k*g)%68;
            auto& p=h[(d+68-b)%68];
            rd.edge(2*g+1,2*(k?pos:(g+68-pos)%68)+k,p+inner[k][slot][!p.empty()]);
        }
    }
}
extern "C" void run(const char* x,int n,int* out){
    for(auto& rd:model){rd.suffix(x,n,out); out+=n;}
}
extern "C" void layers(int depth,char* x,int* counts,uint8_t* four){
    if(depth==5)return;
    for(char c='a';c<='z';c++)if(c!='m'){
        x[depth]=c;
        Bits f[6]{};
        int mask=0;
        for(int i=0;i<4;i++)if(model[i].longest(x,depth+1,f)==depth+1)mask|=1<<i;
        if(!mask)continue;
        counts[2*depth]++;
        if(mask!=15)counts[2*depth+1]++;
        if(depth==3){
            int id=0;
            for(int i=0;i<4;i++)id=id*26+x[i]-'a';
            four[id]=mask;
        }
        layers(depth+1,x,counts,four);
    }
}
