#pragma once
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <iostream>
#include <string>
#include <unordered_map>
#include <vector>

using namespace std;
struct Edge { int from,to,step; string w; };
struct Span { int end; const vector<int>* edges; };
using States=bitset<136>;

struct Wheel {
    vector<Edge> edges;
    // Index every visible part of a move by which ends may be clipped.
    unordered_map<string,vector<int>> groups[4];
    int width=0;
    explicit Wheel(istream& input){
        int count;
        input>>count;
        assert(count>0);
        edges.resize(count);
        for(int id=0;id<count;id++){
            auto& e=edges[id];
            input>>e.from>>e.to>>e.step>>e.w;
            int m=int(e.w.size());
            assert(input && m>0 && e.step>=0 && e.step<68);
            width=max(width,m);
            for(int i=0;i<m;i++)for(int j=i+1;j<=m;j++){
                string part=e.w.substr(i,j-i);
                for(int mask=0;mask<4;mask++){
                    if((i==0 || (mask&1)) && (j==m || (mask&2))){
                        auto& row=groups[mask][part];
                        if(row.empty() || row.back()!=id)row.push_back(id);
                    }
                }
            }
        }
    }
};

struct Lattice {
    const Wheel& wheel;
    int n;
    vector<vector<Span>> spans;
    vector<States> left,right;
    Lattice(const Wheel& w,const string& text):wheel(w),n(text.size()),spans(n),left(n+1),right(n+1){
        left[0].set();
        right[n].set();
        for(int i=0;i<n;i++){
            if(left[i].none())continue;
            for(int j=i+1;j<=min(n,i+w.width);j++){
                const auto& g=w.groups[(i==0)+2*(j==n)];
                auto it=g.find(text.substr(i,j-i));
                if(it==g.end())continue;
                spans[i].push_back({j,&it->second});
                for(int id:it->second){
                    auto& e=w.edges[id];
                    if(left[i][e.from])left[j].set(e.to);
                }
            }
        }
        if(!accepted())return;
        for(int i=n-1;i>=0;i--){
            for(auto span:spans[i])if(right[span.end].any()){
                for(int id:*span.edges){
                    auto& e=w.edges[id];
                    if(right[span.end][e.to] && left[i][e.from])right[i].set(e.from);
                }
            }
        }
        assert(right[0].any());
    }
    bool accepted()const{return left[n].any();}
    template<class F> void visit(int i,F act)const{
        for(auto span:spans[i])if(right[span.end].any()){
            for(int id:*span.edges){
                auto& e=wheel.edges[id];
                if(right[i][e.from] && right[span.end][e.to])act(e,span.end);
            }
        }
    }
};
