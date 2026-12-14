#pragma once
#include <bitset>
#include <fstream>

// Counts of compatible inner-ring shifts, per book and setting.
// Keep the selected pointer fixed, move the other one by u.
// u=34 is also equivalent to moving only the selected pointer by 34.
constexpr int OPTIONS=71;
using ShiftCounts=array<uint32_t,OPTIONS>;
vector<ShiftCounts> shifts;
ofstream details;

void shifts_at(int b,Bits left,Bits right){
    if(!left.any())return;
    bitset<68> hit;
    const uint64_t a[]={left.a,left.b,left.c}, c[]={right.a,right.b,right.c};
    for(int u=0;u<3;u++){
        for(uint64_t f=a[u];f;f&=f-1){
            int s=u*64+__builtin_ctzll(f);
            for(int v=0;v<3;v++){
                for(uint64_t g=c[v];g;g&=g-1){
                    int t=v*64+__builtin_ctzll(g);
                    if(s%2==t%2){
                        int delta=(t-s)/2;
                        hit[(68+(s%2?-delta:delta))%68]=true;
                    }
                }
            }
        }
    }
    assert(hit[0]==left.common(right));
    auto& count=shifts[b];
    for(int i=0;i<68;i++)count[i]+=hit[i];
    count[68]+=hit[0]||hit[34];
    count[69]+=hit.any();
    count[70]++;
}
