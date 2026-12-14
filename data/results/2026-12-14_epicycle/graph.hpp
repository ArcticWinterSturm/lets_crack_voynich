#pragma once
// Dynamics on words emitted by the f57v graph. A node is a language of
// remaining displacement strings. Identical outgoing sets share a node.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <utility>
#include <vector>
using namespace std;

using Bits = uint32_t;
using Edge = pair<int,int>;
struct Arc { int s,v,d; string text; };
using Moves = array<vector<Arc>,128>;
constexpr Bits full=(1<<17)-1;
constexpr int states=136;

struct Graph {
    Moves options;
    map<vector<Edge>,int> lookup;
    vector<vector<Edge>> nodes={{},{}};
    Graph()=default;
    explicit Graph(const string& path) {
        ifstream file(path);
        Arc a;
        while(file>>a.s>>a.v>>a.d>>a.text) options.at(a.text[0]).push_back(a);
        assert(!options['q'].empty());
    }
    int intern(vector<Edge>& e) {
        if(e.empty()) return 0;
        sort(e.begin(),e.end());
        e.erase(unique(e.begin(),e.end()),e.end());
        auto [it,newest]=lookup.emplace(e,int(nodes.size()));
        if(newest) nodes.push_back(e);
        return it->second;
    }
    int compile(const string& w) {
        // Observations [q,next q): the next q starts one additional movement.
        // Its tail remains unobserved, so it only has to start with q.
        int n=w.size();
        vector<array<int,states>> at(n+1);
        for(int i=n;i>=0;i--) {
            array<vector<Edge>,states> groups;
            for(auto& a:options.at(i==n?'q':w[i])) {
                int v=1;
                if(i!=n) {
                    if(w.compare(i,a.text.size(),a.text)) continue;
                    v=at[i+a.text.size()][a.v];
                }
                if(v) groups[i?a.s:0].emplace_back(a.d,v);
            }
            for(int s=0;s<(i?states:1);s++) at[i][s]=intern(groups[s]);
        }
        return at[0][0];
    }
};
