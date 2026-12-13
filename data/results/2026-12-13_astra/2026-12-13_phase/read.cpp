// Whole emissions between arbitrary reachable states. Input graphs come from Python.
// Each trie node holds the transition relation for a complete piece.
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

struct Mask {
    uint64_t bits[3] = {};
    void add(int i) { bits[i/64] |= uint64_t(1) << (i%64); }
    bool any() const { return (bits[0] | bits[1] | bits[2]) != 0; }
    void merge(const Mask& other) {
        for (int i=0;i<3;i++) bits[i] |= other.bits[i];
    }
};

struct Node {
    array<int,128> next{};
    Mask sources;
    array<Mask,192> dest{};
    void advance(const Mask& src, Mask& target) const {
        for (int i=0;i<3;i++) {
            uint64_t x=src.bits[i] & sources.bits[i];
            while(x) {
                target.merge(dest[64*i+__builtin_ctzll(x)]);
                x &= x-1;
            }
        }
    }
};

struct Reader {
    vector<Node> nodes{1};
    Mask start;
    void add(int a, int b, const string& w) {
        int n=0;
        for(unsigned char c : w) {
            assert(c<128);
            if(!nodes[n].next[c]) {
                nodes[n].next[c]=nodes.size();
                nodes.emplace_back();
            }
            n=nodes[n].next[c];
        }
        nodes[n].sources.add(a);
        nodes[n].dest[a].add(b);
    }
    bool accepts(const string& s) const {
        vector<Mask> dp(s.size()+1);
        dp[0]=start;
        size_t last=0;
        for(size_t i=0;i<s.size() && i<=last;i++) {
            if(!dp[i].any())continue;
            int n=0;
            for(size_t j=i;j<s.size();j++) {
                unsigned char c=s[j];
                if(c>=128)break;
                n=nodes[n].next[c];
                if(!n)break;
                nodes[n].advance(dp[i],dp[j+1]);
                if(dp[j+1].any() && j+1>last)last=j+1;
            }
        }
        return dp.back().any();
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    size_t count;
    if(!(cin>>count))return 1;
    vector<string> samples(count);
    for(auto& x:samples)cin>>x;
    int states,edges;
    while(cin>>states>>edges) {
        assert(states<=192);
        Reader r;
        for(int i=0;i<states;i++)r.start.add(i);
        for(int i=0;i<edges;i++){
            int a,b;
            string w;
            if(!(cin>>a>>b>>w))return 2;
            assert(a>=0 && a<states && b>=0 && b<states);
            r.add(a,b,w);
        }
        for(const auto& x:samples) cout << (r.accepts(x)?'1':'0');
        cout << endl;
    }
}
