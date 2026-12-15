#pragma once
#include "../2026-12-14_anchors/wheel.hpp"
#include <random>
#include <numeric>
#include <cmath>

struct Score {
    long long n=0, unique=0, delta=0, step=0, far=0, joint=0, anyDelta=0, cuts=0;
    void add(const Score& y){
        n+=y.n; unique+=y.unique; delta+=y.delta; step+=y.step;
        far+=y.far; joint+=y.joint; anyDelta+=y.anyDelta; cuts+=y.cuts;
    }
    void write()const{
        cout<<" "<<n<<" "<<unique<<" "<<delta<<" "<<step<<" "<<far
            <<" "<<joint<<" "<<anyDelta<<" "<<cuts;
    }
};

// The furthest live edge starting before i determines whether i can be
// internal to a move. A reachable cut alone is insufficient.
Score score(const Lattice& lat,int focus=-1){
    assert(lat.accepted());
    Score out;
    int limit=0;
    vector<int> unique,delta;
    for(int i=0;i<lat.n;i++){
        if(focus>=0 && i>focus)break;
        bool mandatory=i>0 && limit<=i && (focus<0 || i==focus);
        if(i>0 && (focus<0 || i==focus))out.n++;
        bitset<17> residues;
        bitset<68> steps;
        lat.visit(i,[&](const Edge& e,int j){
            limit=max(limit,j);
            if(mandatory){residues.set(e.step%17);steps.set(e.step);}
        });
        if(!mandatory)continue;
        assert(steps.any());
        out.cuts++;
        bool single=lat.right[i].count()==1;
        if(single){unique.push_back(i);out.unique++;}
        if(residues.count()==1){
            out.anyDelta++;
            if(residues[11]){
                delta.push_back(i);
                out.delta++;
                out.joint+=single;
            }
        }
        out.step+=steps.count()==1 && steps[11];
    }
    if(focus<0)for(int i:unique){
        if(none_of(delta.begin(),delta.end(),[i](int j){return abs(i-j)<=6;}))out.far++;
    }
    return out;
}

struct Run {
    string name,x;
    vector<string> groups;
    bool ok;
    Score original;
    int band()const{return x.size()<10?0:x.size()<30?1:x.size()<100?2:3;}
};

struct Data {
    Wheel wheel;
    vector<string> books;
    vector<Run> runs;
    explicit Data(istream& input):wheel(input){
        int n;
        input>>n;
        books.resize(n);
        for(auto& seq:books)input>>seq;
        string name;
        while(input>>name>>n){
            Run r;
            r.name=name;
            r.groups.resize(n);
            for(auto& w:r.groups){input>>w;r.x+=w;}
            Lattice all(wheel,r.x);
            r.ok=all.accepted();
            if(r.ok)r.original=score(all);
            runs.push_back(move(r));
        }
    }
};
