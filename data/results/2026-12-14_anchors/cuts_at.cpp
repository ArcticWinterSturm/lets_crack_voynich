// At an internal raw boundary either a move passes over it, or a connected
// path arrives and leaves. Only the second case has a state at this cut.
#include "wheel.hpp"

struct Cut {
    bool crossing=false;
    States states;
    bitset<17> residues;
    bitset<68> advances;
    int count=0;
    void print()const{
        cout<<" "<<crossing<<" "<<states.count()<<" "<<residues.to_ulong()<<" "
            <<advances.count()<<" "<<count;
    }
};

vector<Cut> inspect(const Lattice& lat,int focus=-1){
    vector<Cut> out(lat.n);
    for(int i=0;i<lat.n;i++){
        if(focus>=0 && i>focus)break;
        lat.visit(i,[&](const Edge& e,int j){
            auto& x=out[i];
            x.states.set(e.from);
            x.residues.set(e.step%17);
            x.advances.set(e.step);
            x.count++;
            for(int k=i+1;k<j;k++)out[k].crossing=true;
        });
        assert(out[i].states==lat.right[i]);
        assert(out[i].crossing || out[i].count);
    }
    return out;
}

int main(){
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    Wheel wheel(cin);
    string name,x;
    while(cin>>name>>x){
        Lattice all(wheel,x);
        cout<<name<<" "<<all.n<<" "<<all.accepted()<<"\n";
        if(!all.accepted())continue;
        auto cuts=inspect(all);
        for(int i=1;i<all.n;i++){
            int begin=max(0,i-6),end=min(all.n,i+6);
            const auto& full=cuts[i];
            Cut local=full;
            if(begin || end!=all.n){
                Lattice clip(wheel,x.substr(begin,end-begin));
                assert(clip.accepted());
                local=inspect(clip,i-begin)[i-begin];
            }
            assert((full.states & ~local.states).none());
            assert((full.residues & ~local.residues).none());
            assert(!full.crossing || local.crossing);
            cout<<i;
            full.print();
            local.print();
            cout<<" "<<full.states<<" "<<full.advances<<"\n";
        }
    }
}
