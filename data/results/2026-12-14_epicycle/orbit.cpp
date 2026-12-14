#include "graph.hpp"

struct Schedule {
    int length=1;
    int delta[68][68]={};
    void set_steps(const array<int,68>& speed) {
        length=all_of(speed.begin(),speed.end(),[&](int v){return v==speed.front();})?1:68;
        for(int d=0;d<68;d++) for(int t=0;t<length;t++)
            delta[d][t]=(speed[t]-d+102)%68-34;
    }
    template<int T>
    vector<int> solve(const Graph& graph) const {
        static vector<array<Bits,T+1>> seen;
        seen.resize(graph.nodes.size());
        seen[1].fill(full);
        vector<int> count(seen.size());
        count[1]=68*17;
        for(int j=2;j<int(seen.size());j++) {
            auto& out=seen[j];
            out.fill(0);
            for(auto [d,v]:graph.nodes[j]) {
                if(!count[v]) continue;
                const auto& prev=seen[v];
                for(int t=0;t<T;t++) {
                    int diff=delta[d][t];
                    if constexpr(T==1) {
                        if(diff>=-16&&diff<=16) out[t]|=diff>=0?(prev[t+1]<<diff)&full:prev[t+1]>>(-diff);
                    } else {
                        unsigned left=(diff>=0 && diff<=16)?diff:17;
                        unsigned right=(diff<0 && diff>=-16)?-diff:17;
                        out[t]|=((prev[t+1]<<left)&full)|(prev[t+1]>>right);
                    }
                }
            }
            out[length]=out[0];
            int total=0;
            for(int t=0;t<length;t++) total+=__builtin_popcount(out[t]);
            count[j]=total*(68/length);
        }
        return count;
    }
};

int main(int argc,char**argv){
    if(argc!=4) return 1;
    Graph graph(argv[1]);
    ifstream samples(argv[2]);
    int label,folio;
    string word;
    map<string,int> cache;
    map<pair<int,int>,map<int,int>> weights;
    while(samples>>label>>folio>>word){
        if(!cache.count(word)) cache[word]=graph.compile(word);
        weights[{label,folio}][cache.at(word)]++;
    }
    assert(!weights.empty());
    cerr<<"before "<<graph.nodes.size()<<" nodes"<<endl;
    graph.lookup.clear();
    vector<int> ids(graph.nodes.size());
    ids[1]=1;
    for(auto& [key,items]:weights) for(auto [j,w]:items) if(j>1) ids[j]=-1;
    for(int j=int(ids.size())-1;j>=2;j--) if(ids[j])
        for(auto [d,v]:graph.nodes[j]) if(v>1) ids[v]=-1;
    int k=2;
    for(int j=2;j<int(ids.size());j++) if(ids[j]) {
        for(auto& e:graph.nodes[j]) e.second=ids[e.second];
        if(k!=j) graph.nodes[k]=move(graph.nodes[j]);
        ids[j]=k++;
    }
    graph.nodes.resize(k);
    for(auto& [key,items]:weights){
        map<int,int> compressed;
        for(auto [j,w]:items)compressed[ids[j]]+=w;
        items=move(compressed);
    }
    size_t links=0;
    for(auto& n:graph.nodes) links+=n.size();
    cerr<<cache.size()<<" words "<<graph.nodes.size()<<" nodes "<<links<<" edges\n";
    ifstream clocks(argv[3]);
    string name;
    while(clocks>>name) {
        array<int,68> speed;
        for(auto& k:speed) {clocks>>k;assert(clocks&&k>=0&&k<68);}
        Schedule rule;
        rule.set_steps(speed);
        auto counts=rule.length==1?rule.solve<1>(graph):rule.solve<68>(graph);
        for(auto& [key,items]:weights) {
            long all=0,free=0,hits=0,mass=0;
            for(auto [j,w]:items) {
                all+=w;
                if(j) free+=w;
                if(counts[j]) hits+=w;
                mass+=long(counts[j])*w;
            }
            cout<<name<<' '<<key.first<<' '<<key.second<<' '<<all<<' '<<free<<' '<<hits<<' '<<mass<<'\n';
        }
        cout.flush();
    }
}
