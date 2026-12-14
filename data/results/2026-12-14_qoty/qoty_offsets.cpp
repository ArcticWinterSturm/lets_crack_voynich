// Enumerate the two paths with the same absolute spokes in raw slot coordinates.
// Input is the compact unit00 table. Ring positions use zero-based arithmetic.
#include <array>
#include <cassert>
#include <iostream>
#include <string>
using namespace std;

using Slot = array<string,2>;
Slot slots[3][68];
int shiftBy[2];
int mod(int x){return (x+136)%68;}
string emit(int outer, int ring, int inner){
    const auto& a=slots[0][mod(outer)][0];
    const auto& b=slots[ring+1][mod(inner)][!a.empty()];
    return a+b;
}
bool permitsQ(int a,int b,int last){
    // Undo the preceding q move to either possible previous ring.
    const int p=last?b:a;
    for(int old=0;old<68;old++){
        for(int other=0;other<2;other++){
            int prev=last==other?old:(last?a:b);
            if(emit(p-prev-shiftBy[other],last,p-old)=="q")return true;
        }
    }
    return false;
}
int main(){
    for(auto& ring:slots)for(auto& cell:ring)for(auto& w:cell){
        cin>>w;
        assert(cin);
        if(w=="-")w.clear();
    }
    int any=0,prior=0,same=0,priorSame=0,priorZero=0;
    for(int h=0;h<68;h++)for(int g=0;g<68;g++){
        shiftBy[0]=h;
        shiftBy[1]=g;
        int found=0,afterQ=0,zero=0;
        // Put the shared o spoke at zero. The second move must select the
        // same ring on both paths. To reconverge, the other pointer must
        // already be zero. r is the ring selected on the second move.
        for(int r=0;r<2;r++)for(int old=0;old<68;old++){
            int a=r?0:old,b=r?old:0;
            for(int last=0;last<2;last++){
                int prev=last?b:a;
                int outer=-prev-shiftBy[last];
                if(emit(outer,0,-a)!="o"||emit(outer,1,-b)!="o")continue;
                for(int p=0;p<68;p++){
                    auto x=emit(p-h,r,p-(r?b:0));
                    auto y=emit(p-g,r,p-(r?0:a));
                    if(!((x=="k"&&y=="t")||(x=="t"&&y=="k")))continue;
                    found++;
                    bool q=permitsQ(a,b,last);
                    afterQ+=q;
                    zero+=q&&prev==0;
                    if(h==13&&g==32)
                        cout<<"o at zero, starting pointers "<<a<<' '<<b<<" last "<<last+3
                            <<" next spoke "<<p<<" ring "<<r+3<<" routes "<<x<<' '<<y
                            <<" preceded by q "<<q<<'\n';
                }
            }
        }
        any+=found>0;
        prior+=afterQ>0;
        same+=(h==g&&found);
        priorSame+=(h==g&&afterQ);
        priorZero+=zero>0;
        if((h==13||h==19)&&g==32)
            cout<<h<<' '<<g<<" switches "<<found<<" after q "<<afterQ<<" also zero step "<<zero<<'\n';
        if(h==13&&g==32)assert(found==1&&afterQ==1&&zero==1);
    }
    cout<<"ordered 4624 any "<<any<<" after q "<<prior<<" after q and zero step "<<priorZero<<'\n';
    cout<<"common 68 any "<<same<<" after q "<<priorSame<<'\n';
}
