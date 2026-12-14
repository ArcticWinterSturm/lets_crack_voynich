#include "wheel.hpp"

// Compile the data once per offset, solve all 68 fixed speeds.
void measure(Graph& g,const vector<Sample>& data,int id,int h) {
    vector<int> roots;
    for(auto& x:data) roots.push_back(g.compile(x.word));
    vector<Bits> mask(g.nodes.size());
    mask[1]=full;
    for(int a=0;a<68;a++){
        for(int i=2;i<int(mask.size());i++) {
            Bits x=0;
            for(auto [d,v]:g.nodes[i]) {
                int diff=(a-d+102)%68-34;
                if(diff>=-16&&diff<=16)
                    x|=diff>=0?(mask[v]<<diff)&full:mask[v]>>(-diff);
                if(x==full)break;
            }
            mask[i]=x;
        }
        array<array<int,4>,3> stats{};
        for(int i=0;i<int(data.size());i++){
            auto& sample=data[i];
            auto& row=stats[sample.group];
            int j=roots[i];
            row[0]+=bool(j);
            row[1]+=bool(mask[j]);
            row[2]+=sample.count*bool(mask[j]);
            row[3]+=__builtin_popcount(mask[j]);
        }
        cout<<id<<' '<<h<<' '<<a;
        for(auto& row:stats)for(int n:row)cout<<' '<<n;
        cout<<'\n';
    }
}
int main(int argc,char** argv){
    if(argc!=6&&argc!=7)return 1;
    Wheel wheel(argv[1]);
    ifstream samples(argv[2]),turns(argv[3]);
    vector<Sample> data;
    Sample x;
    while(samples>>x.group>>x.count>>x.word) {
        if(!x.group||argc==7)data.push_back(x);
    }
    assert(!data.empty());
    map<int,set<int>> offsets;
    int id,r,s;
    if(argc==7){
        ifstream selection(argv[6]);
        int h;
        while(selection>>id>>h)offsets[id].insert(h);
    }
    while(turns>>id>>r>>s){
        if(id<stoi(argv[4])||id>=stoi(argv[5]))continue;
        for(int h=0;h<68;h++) {
            if(argc==7&&!offsets[id].count(h))continue;
            Graph graph=wheel.build(h,r,s);
            measure(graph,data,id,h);
        }
        cout.flush();
    }
}
