// Build sets of possible end states from the left and start states from
// the right. Only equal consecutive input letters may change another pointer.
#include "../2026-12-14_outgoing/pairs.hpp"
#include <bitset>
#include <fstream>

using Mask = bitset<136>;
using Layer = array<Mask,8>;
struct Edge { int s,t,d,i,j; };
string head[68], inner[2][68][2], form;
int n, freedom;
Mask parity[2];
vector<Edge> edges[2][8][136];
vector<Edge> zeros[2];
vector<vector<int>> hits;
vector<int> base;
ofstream locations;

Bits pack(const Mask& m){
    Bits out;
    for(int s=m._Find_first();s<136;s=m._Find_next(s)){
        auto& word = s<64 ? out.a : s<128 ? out.b : out.c;
        word |= uint64_t(1)<<(s%64);
    }
    return out;
}

Mask relax(Mask m){
    if(freedom==34) return m | (m<<68) | (m>>68);
    if(freedom==1){
        for(const auto& v:parity) if((m&v).any())m|=v;
    }
    return m;
}

// direction 0 follows complete left copies. Direction 1 works backwards
// from a possibly clipped final move in the right copy.
void walk(int dir, const Layer& active, string& path){
    int done=dir?0:n;
    if(active[done].any()){
        string reverse_path(path.rbegin(),path.rend());
        Bits states=pack(active[done]);
        if(dir)insert(2,0,reverse_path,states);
        else{
            insert(0,0,reverse_path,states);
            reverse_path.pop_back();
            insert(1,0,reverse_path,states);
        }
    }
    if(int(path.size())==n)return;
    Layer before=active;
    for(auto& m:before)if(m.any())m=relax(m);
    array<Layer,17> children{};
    unsigned seen=0;
    for(int i=0;i<=n;i++)if(i!=done && active[i].any()){
        const auto& m=active[i];
        for(int s=m._Find_first();s<136;s=m._Find_next(s)){
            for(auto e:edges[dir][i][s]){
                children[e.d][e.j].set(e.t);
                seen|=1u<<e.d;
            }
        }
    }
    for(auto e:zeros[dir])if(before[e.i][e.s]){
        children[0][e.j].set(e.t);
        seen|=1u;
    }
    for(unsigned z=seen;z;z&=z-1){
        int d=__builtin_ctz(z);
        if(d==0)for(auto& m:children[d])m=relax(m);
        path.push_back('A'+d);
        walk(dir,children[d],path);
        path.pop_back();
    }
}

void build(int a,int b){
    trie.clear();
    trie.resize(3);
    for(auto& dir:edges)for(auto& row:dir)for(auto& v:row)v.clear();
    for(auto& v:zeros)v.clear();
    auto add=[](int dir,Edge e){
        if(!e.d)zeros[dir].push_back(e);
        else edges[dir][e.i][e.s].push_back(e);
    };
    for(int s=0;s<136;s++){
        int g=s/2,last=s%2;
        for(int d=0;d<68;d++){
            string h=head[(d+68-(last?b:a))%68];
            for(int k=0;k<2;k++){
                int p=(d+last*g)%68;
                int r=(p+68-k*g)%68;
                string w=h+inner[k][r][!h.empty()];
                if(k==1 && r==11 && !last && !h.empty())w+="e";
                if(w.empty() || w.find('@')!=string::npos)continue;
                assert(w.find('q',1)==string::npos);
                int t=2*(k?p:(g+68-p)%68)+k;
                for(int i=0;i<n;i++){
                    int j=i+int(w.size());
                    if(form.compare(i,min(j,n)-i,w,0,min(j,n)-i))continue;
                    if(j<=n)add(0,{s,t,d%17,i,j});
                    add(1,{t,s,d%17,min(j,n),i});
                }
            }
        }
    }
    for(int dir=0;dir<=1;dir++){
        Layer x{};
        x[dir?n:0].set();
        string path;
        walk(dir,x,path);
    }
}

constexpr int depth=4, radix=18;
constexpr int scale[]={1,18,324,5832,104976};
vector<int> bucket[scale[depth]], delta, owner, counts;
void count_matches(int node,int code,int length){
    if(length==depth || trie[node].hit){
        int width=scale[depth-length];
        for(int id=code*width;id<(code+1)*width;id++){
            for(int j:bucket[id]){
                Set left{},right{};
                if(!scan(delta,2,j,1,right))continue;
                scan(delta,0,j-1,-1,left);
                // One missing difference is allowed at a book start only.
                int start=max(0,j-n);
                if(find(delta.begin()+start,delta.begin()+j,17)!=delta.begin()+j)
                    scan(delta,1,j-1,-1,left,true);
                if(left[0].common(right[0])){
                    int b=owner[j];
                    counts[b]++;
                    hits[b].push_back(j-base[b]);
                }
            }
        }
        return;
    }
    for(int d=0;d<17;d++){
        int next=trie[node].next[d];
        if(next)count_matches(next,code*radix+d,length+1);
    }
}

string item(){
    string s;
    cin>>s;
    return s=="-"?"":s;
}
int main(int argc,char** argv){
    ios::sync_with_stdio(false);
    assert(argc==6);
    locations.open(argv[5]);
    assert(locations.is_open());
    form=argv[1];
    assert(form=="qokeedy"||form=="qokeey");
    n=form.size();
    freedom=stoi(argv[2]);
    assert(freedom==0 || freedom==34 || freedom==1);
    for(int s=0;s<136;s++)parity[s%2].set(s);
    for(auto& w:head)w=item();
    for(auto& ring:inner)for(auto& cell:ring)for(auto& w:cell)w=item();
    string seq;
    while(cin>>seq){
        base.push_back(owner.size());
        hits.emplace_back();
        owner.insert(owner.end(),seq.size(),counts.size());
        counts.push_back(0);
        delta.push_back(17);
        for(int i=1;i<int(seq.size());i++)delta.push_back((seq[i]-seq[i-1]+17)%17);
    }
    for(int j=1;j<int(delta.size());j++)if(delta[j]!=17){
        int code=0;
        for(int i=0;i<depth;i++)code=code*radix+(j+i<int(delta.size())?delta[j+i]:17);
        bucket[code].push_back(j);
    }
    for(int k=stoi(argv[3]);k<stoi(argv[4]);k++){
        build(k/68,k%68);
        fill(counts.begin(),counts.end(),0);
        count_matches(2,0,0);
        for(int b=0;b<int(hits.size());b++){
            auto& v=hits[b];
            if(n==7 && v.size()>=15){
                sort(v.begin(),v.end());
                for(int j=1;j<int(v.size());j++)if(v[j]-v[j-1]<=7)
                    locations<<k<<" "<<b<<" "<<v[j-1]<<" "<<v[j]<<"\n";
            }
            v.clear();
        }
        cout<<k/68<<" "<<k%68;
        for(auto c:counts)cout<<" "<<c;
        cout<<"\n";
    }
}
