#include "wheel.hpp"
#include <tuple>

using Arcs = multiset<tuple<int,int,int,string>>;
Arcs flatten(const Graph& g) {
    Arcs result;
    for(auto& list:g.options) for(auto& a:list)
        result.emplace(a.s,a.v,a.d,a.text);
    return result;
}
int main(int argc,char** argv){
    if(argc!=2)return 1;
    string dir=string(argv[1])+"/";
    Wheel wheel(dir+"slots");
    for(int h=0;h<68;h++) {
        Graph original(dir+"band_graph"+to_string(h));
        assert(flatten(original)==flatten(wheel.build(h,0,0)));
    }
    cout<<"all 68 reconstructed move tables agree with the reference\n";
}
