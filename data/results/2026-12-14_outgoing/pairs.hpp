#pragma once
// At each input position j, scan the differences before and from j.
// Count j just once per ordered pair, however many moves or cuts fit.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <random>
#include <string>
#include <vector>
using namespace std;
struct Bits{
    uint64_t a=0,b=0,c=0;
    void add(Bits v){a|=v.a;b|=v.b;c|=v.c;}
    bool any()const{return a||b||c;}
    bool common(Bits v)const{return (a&v.a)||(b&v.b)||(c&v.c);}
};
using Set=array<Bits,4>;
struct Node{
    int next[17]={};
    Set v{};
    bool hit=false;
};
vector<Node> trie(3);
void insert(int s,int f,string ds,Bits value){
    if(ds!="-")for(char c:ds){
        int x=c-'A';
        if(!trie[s].next[x]){
            trie[s].next[x]=trie.size();
            trie.emplace_back();
        }
        s=trie[s].next[x];
    }
    trie[s].hit=true;
    trie[s].v[f].add(value);
}
bool scan(const vector<int>& d, int s, int start, int step, Set& out, bool exactStart=false){
    bool found=false;
    for(int p=start;;p+=step){
        if(trie[s].hit && (!exactStart || p==0 || d[p]==17)){
            for(int f=0;f<4;f++)out[f].add(trie[s].v[f]);
            found=true;
        }
        if(p<=0 || p>=int(d.size()) || d[p]==17)break;
        s=trie[s].next[d[p]];
        if(!s)break;
    }
    return found;
}
