#include "graph.hpp"

using Circle = __uint128_t;
constexpr Circle mask=(Circle(1)<<68)-1;
inline Circle rotate68(Circle x,int offset) {
    return ((x<<offset)&mask)|(x>>(68-offset));
}
Circle widen(Circle x,int w) {
    for(int k=1;w>0;k*=2) {
        x|=rotate68(x,min(k,w));
        w-=k;
    }
    return x;
}

struct Solver {
    const Graph& graph;
    vector<Circle> expanded;
    vector<int> order;
    vector<int> roots;
    Solver(const Graph& g,vector<int> r):graph(g),expanded(g.nodes.size()),roots(move(r)) {
        vector<bool> seen(g.nodes.size());
        for(int i:roots) seen[i]=true;
        for(int i=int(seen.size())-1;i>=2;i--) if(seen[i]) {
            for(auto [d,v]:graph.nodes[i]) seen[v]=true;
            order.push_back(i);
        }
        reverse(order.begin(),order.end());
    }
    // One bit per observable type. j is the index of the last spoke in
    // the previous window. It must equal k + speed - displacement mod 68.
    uint64_t solve(int a,int w) {
        assert(roots.size()<=64);
        expanded[1]=widen(full,w);
        for(int i:order) {
            Circle x=0;
            for(auto [d,v]:graph.nodes[i]) {
                x|=rotate68(expanded[v],(a+68-d)%68);
                if((x&full)==full) break;
            }
            expanded[i]=widen(x&full,w);
        }
        uint64_t hits=0;
        for(size_t i=0;i<roots.size();i++) if(expanded[roots[i]])hits|=uint64_t(1)<<i;
        return hits;
    }
};

int main(int argc,char** argv){
    if(argc!=4)return 1;
    Graph graph(argv[1]);
    ifstream words(argv[2]);
    int id,weight;
    string word;
    vector<int> roots;
    while(words>>id>>weight>>word) {
        assert(id==int(roots.size()));
        roots.push_back(graph.compile(word));
    }
    assert(!roots.empty());
    Solver solver(graph,roots);
    int h=stoi(argv[3]);
    // w=52 expands even a single spoke into 53 positions. Every set
    // of 53 consecutive positions intersects the 17-position window.
    for(int a=0;a<68;a++){
        uint64_t prev=0;
        for(int w=0;w<=52;w++){
            uint64_t hits=solver.solve(a,w);
            assert((prev&hits)==prev);
            if(!w||prev!=hits)cout<<h<<' '<<a<<' '<<w<<' '<<hits<<'\n';
            prev=hits;
            bool all=true;
            for(size_t i=0;i<roots.size();i++)
                if(bool(roots[i])!=bool(hits&(uint64_t(1)<<i)))all=false;
            if(all)break;
            assert(w!=52);
        }
    }
}
