#include "wheel.hpp"
#include <unordered_map>

// Support before the first move. Allow the last move to be clipped.
using Layer = array<Bits,states>;
struct Reader {
    Moves options;
    unordered_map<string,Layer> suffix;
    Reader(const Graph& graph,int speed) {
        for(auto& list:graph.options)for(auto a:list){
            a.d=(speed-a.d+102)%68-34;
            if(abs(a.d)<=16)options.at(a.text.front()).push_back(a);
        }
        suffix[""].fill(full);
    }
    const Layer& solve(const string& w){
        auto it=suffix.find(w);
        if(it!=suffix.end())return it->second;
        Layer x{};
        for(auto& a:options.at(w.front())){
            size_t n=min(w.size(),a.text.size());
            if(w.compare(0,n,a.text,0,n))continue;
            Bits next=solve(w.substr(n))[a.v];
            x[a.s]|=a.d<0?(next>>-a.d):(next<<a.d)&full;
        }
        return suffix.emplace(w,x).first->second;
    }
    Bits mask(const string& w){
        Bits answer=0;
        for(Bits m:solve(w))answer|=m;
        return answer;
    }
};
int main(int argc,char**argv){
    if(argc!=4)return 1;
    Wheel wheel(argv[1]);
    Graph graph=wheel.build(32,0,0);
    Reader reader(graph,stoi(argv[2]));
    ifstream input(argv[3]);
    string word;
    while(input>>word)cout<<reader.mask(word)<<'\n';
}
