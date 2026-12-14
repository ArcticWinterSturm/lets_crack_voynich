#pragma once
#include "graph.hpp"

struct Slot { string head,tail; };
struct Sample {int group,count; string word;};
using Rim=array<Slot,68>;
struct Wheel {
    Rim outer,first,second;
    explicit Wheel(const string& path) {
        ifstream file(path);
        for(auto ring:{&outer,&first,&second})for(auto& x:*ring) {
            file>>x.head>>x.tail;
            assert(file);
            if(x.head=="_")x.head.clear();
            if(x.tail=="_")x.tail.clear();
        }
    }
    Graph build(int h,int r,int s,bool empty=false) const {
        Graph graph;
        for(int u=0;u<136;u++){
            int gap=u/2;
            int last=(u%2?gap:0);
            for(int d=0;d<68;d++){
                int p=(last+d)%68;
                auto& head=outer[(d-h+68)%68].head;
                for(int k=0;k<2;k++){
                    auto& slot=k?second[(p-gap+s+68)%68]:first[(p+r)%68];
                    string w=head+(head.empty()?slot.head:slot.tail);
                    if(w.empty()&&empty)w="~";
                    if(w.empty()||w.find('@')!=string::npos)continue;
                    assert(w.find('q',1)==string::npos);
                    int v=2*(k?p:(gap-p+68)%68)+k;
                    graph.options.at(w[0]).push_back({u,v,d,w});
                }
            }
        }
        return graph;
    }
};
