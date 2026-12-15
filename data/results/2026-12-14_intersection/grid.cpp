// Scan independent stretches for connected paths. Codes 2 exact, 1 rescued, 0 neither.
// The synthetic panel (last third) only needs exact reading.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <string>
#include <vector>
using namespace std;

struct Mask {
    uint64_t bits[3]{};
    void set(int s) { bits[s/64] |= uint64_t(1) << (s%64); }
    bool any() const { return bits[0] | bits[1] | bits[2]; }
    void add(const Mask& v) { for(int i=0;i<3;i++) bits[i] |= v.bits[i]; }
    bool hits(const Mask& v) const {
        return (bits[0]&v.bits[0]) | (bits[1]&v.bits[1]) | (bits[2]&v.bits[2]);
    }
};
const Mask all{{~0ULL,~0ULL,255}};

struct Relation {
    Mask src,dst;
    array<Mask,136> row,col;

    Mask apply(Mask m, bool reverse=false) const {
        auto& from=reverse?dst:src;
        auto& to=reverse?src:dst;
        auto& rows=reverse?col:row;
        uint64_t missed=0;
        for(int i=0;i<3;i++){
            m.bits[i]&=from.bits[i];
            missed |= from.bits[i]^m.bits[i];
        }
        if(!missed) return to;
        Mask out;
        for(int i=0;i<3;i++){
            for(auto v=m.bits[i];v;v&=v-1)
                out.add(rows[64*i+__builtin_ctzll(v)]);
        }
        return out;
    }
};

// Only the destination set matters for a left clip, and only the source
// set for a right clip. Interior tokens need both directions of the relation.
struct Dictionary {
    map<string,int> ids[3];
    vector<vector<int>> clips;
    vector<Relation> rel;
    int width=0;
    int id(int kind,const string& w) {
        return ids[kind].emplace(w,int(ids[kind].size())).first->second;
    }
    void finish() {
        rel.resize(ids[0].size());
        clips.resize(rel.size());
        for(auto& [w,u]:ids[0]){
            width=max(width,int(w.size()));
            for(int i=0;i<int(w.size());i++){
                clips[u].push_back(id(1,w.substr(i)));
                clips[u].push_back(id(2,w.substr(0,i+1)));
            }
        }
    }
    vector<Mask> begin,end;
    void update() {
        begin.assign(ids[1].size(),Mask{});
        end.assign(ids[2].size(),Mask{});
        for(int u=0;u<int(rel.size());u++){
            auto& c=clips[u];
            for(int i=0;i<int(c.size());i+=2){
                begin[c[i]].add(rel[u].dst);
                end[c[i+1]].add(rel[u].src);
            }
        }
    }
} dict;

int emission[2][68][2][68];
void prepare(){
    string head[68],inner[2][68][2];
    auto item=[](){string w; cin>>w; return w=="-"?"":w;};
    for(auto& h:head) h=item();
    for(auto& ring:inner) for(auto& pair:ring) for(auto& w:pair) w=item();
    for(int last=0;last<2;last++) for(int i=0;i<68;i++)
        for(int k=0;k<2;k++) for(int j=0;j<68;j++){
            auto& h=head[i];
            string w=h+inner[k][j][!h.empty()];
            if(!last && k && j==11 && !h.empty()) w+="e";
            emission[last][i][k][j]=(w.empty() || w.find('@')!=string::npos)?-1:dict.id(0,w);
        }
    dict.finish();
}

void wheel(int a,int b){
    fill(dict.rel.begin(),dict.rel.end(),Relation{});
    for(int s=0;s<136;s++){
        int g=s/2,last=s%2;
        for(int d=0;d<68;d++){
            int pos=(d+last*g)%68;
            int head=(d+68-(last?b:a))%68;
            for(int k=0;k<2;k++){
                int u=emission[last][head][k][(pos+68-k*g)%68];
                if(u<0) continue;
                int t=2*(k?pos:(g+68-pos)%68)+k;
                auto& r=dict.rel[u];
                r.src.set(s); r.dst.set(t);
                r.row[s].set(t); r.col[t].set(s);
            }
        }
    }
    dict.update();
}

struct Span { int j,u; };
struct Position { int start,stop,edits; };
struct Run {
    int n;
    vector<Position> pos;
    vector<Span> spans;
    Run(const string& x,bool sensitivity):n(x.size()){
        // Even after a deletion, no single emission can cover the entire run.
        assert(n>dict.width+1);
        for(int i=0;i<n;i++){
            Position p{int(spans.size()),0,0};
            for(int drop=0;drop<=int(sensitivity);drop++){
                for(int j=i+1+drop;j<=min(n,i+dict.width+drop);j++){
                    auto& ids=dict.ids[i==0?1:j==n?2:0];
                    for(int z=i;z<(drop?j:i+1);z++){
                        if(drop && z>i && x[z]==x[z-1]) continue;
                        string w=x.substr(i,j-i);
                        if(drop) w.erase(z-i,1);
                        auto it=ids.find(w);
                        if(it!=ids.end()) spans.push_back({j,it->second});
                    }
                }
                if(!drop) p.stop=spans.size();
            }
            p.edits=spans.size();
            pos.push_back(p);
        }
    }
    char test(bool sensitivity,vector<Mask>& f,vector<Mask>& b) const {
        f.assign(n+1,Mask{});
        f[0]=all;
        int far=0;
        for(int i=0;i<=far && i<n;i++) if(f[i].any()){
            auto p=pos[i];
            for(int h=p.start;h<p.stop;h++){
                auto [j,u]=spans[h];
                if(j==n){
                    if(f[i].hits(dict.end[u])) return '2';
                }else{
                    f[j].add(i==0?dict.begin[u]:dict.rel[u].apply(f[i]));
                    if(f[j].any()) far=max(far,j);
                }
            }
        }
        if(!sensitivity) return '0';
        // At least one emission survives around the dropped character. Attach
        // a boundary deletion to either neighbor. Clipped ends are allowed.
        b.assign(n+1,Mask{});
        b[n]=all;
        int near=n;
        for(int i=n-1;i>=0 && i+dict.width+1>=near;i--){
            auto p=pos[i];
            if(f[i].any()) for(int h=p.stop;h<p.edits;h++){
                auto [j,u]=spans[h];
                if(!b[j].any()) continue;
                if(i==0 ? b[j].hits(dict.begin[u]) :
                   j==n ? f[i].hits(dict.end[u]) :
                   b[j].hits(dict.rel[u].apply(f[i]))) return '1';
            }
            if(i==0) break;
            for(int h=p.start;h<p.stop;h++){
                auto [j,u]=spans[h];
                if(b[j].any()) b[i].add(j==n?dict.end[u]:dict.rel[u].apply(b[j],true));
            }
            if(b[i].any()) near=i;
        }
        return '0';
    }
};

int main(int argc,char** argv){
    ios::sync_with_stdio(false);
    assert(argc==3);
    prepare();
    int n; cin>>n;
    vector<Run> runs;
    for(int i=0;i<3*n;i++){
        string x; cin>>x;
        runs.emplace_back(x,i<2*n);
    }
    vector<Mask> f,b;
    for(int z=stoi(argv[1]);z<stoi(argv[2]);z++){
        wheel(z/68,z%68);
        for(int i=0;i<3*n;i++) cout<<runs[i].test(i<2*n,f,b);
        cout<<'\n';
    }
}
