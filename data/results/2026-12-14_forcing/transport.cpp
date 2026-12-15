#include "measure.hpp"
#include <map>

struct Site {
    int state=-1;
    bool eleven=false;
    int end=-1;
    int same=0,any=0,delta=0;
};
struct Trace {
    bool ok;
    vector<Site> at;
    int longest=0;
    Trace(const Wheel& wheel,const string& x){
        Lattice lat(wheel,x);
        ok=lat.accepted();
        if(!ok)return;
        at.resize(x.size());
        vector<int> lengths(x.size()+1);
        int covered=0;
        for(int i=0;i<lat.n;i++){
            int next=0,count=0;
            bitset<17> residues;
            lat.visit(i,[&](const Edge& e,int j){
                next=max(next,j);
                count++;
                residues.set(e.step%17);
                at[i].end=i+int(e.w.size());
            });
            if(i && covered<=i){
                assert(count>0);
                if(lat.right[i].count()==1)at[i].state=lat.right[i]._Find_first();
                at[i].eleven=residues.count()==1 && residues[11];
                if(count==1 && at[i].end<=lat.n){
                    lengths[at[i].end]=lengths[i]+1;
                    longest=max(longest,lengths[i]+1);
                }
            }
            covered=max(covered,next);
        }
    }
};

int main(int argc,char** argv){
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    assert(argc==2);
    string mode=argv[1];
    assert(mode=="all" || mode=="middle");
    mt19937 rng(mode=="all"?141400:141401);
    Data data(cin);
    for(const auto& r:data.runs)if(r.ok){
        int n=r.groups.size();
        vector<int> start(n+1);
        for(int g=0;g<n;g++)start[g+1]=start[g]+int(r.groups[g].size());
        Trace base(data.wheel,r.x);
        assert(base.ok);
        auto& original=base.at;
        map<int,int> chains;
        unordered_map<string,Trace> saved;
        saved.emplace(r.x,base);
        int valid=0,changed=0,same7=0,same9=0;
        for(int k=0;k<63;k++){
            vector<int> order(n),where(n);
            iota(order.begin(),order.end(),0);
            if(mode=="all")shuffle(order.begin(),order.end(),rng);
            else if(n>3)shuffle(order.begin()+1,order.end()-1,rng);
            string x;
            for(int g:order){
                where[g]=x.size();
                x+=r.groups[g];
            }
            auto it=saved.try_emplace(x,data.wheel,x).first;
            const auto& tr=it->second;
            if(!tr.ok)continue;
            valid++;
            chains[tr.longest]++;
            if(x==r.x)continue;
            changed++;
            same7+=tr.longest>=7;
            same9+=tr.longest>=9;
            for(int g=0;g<n;g++)for(int j=start[g];j<start[g+1];j++){
                Site& orig=original[j];
                const Site& now=tr.at[where[g]+j-start[g]];
                orig.same+=now.state==orig.state;
                orig.any+=now.state>=0;
                orig.delta+=now.eleven;
            }
        }
        cout<<"run "<<r.name<<" "<<valid<<" "<<changed<<" "<<base.longest<<" "<<same7<<" "<<same9;
        for(auto pair:chains)cout<<" "<<pair.first<<" "<<pair.second;
        cout<<"\n";
        for(int g=0;g<n;g++)for(int j=start[g];j<start[g+1];j++){
            auto& o=original[j];
            if(o.state<0 && !o.eleven)continue;
            cout<<"site "<<r.name<<" "<<j<<" "<<j-start[g]<<" "<<o.state<<" "<<o.eleven
                <<" "<<o.same<<" "<<o.any<<" "<<o.delta;
            for(int rad=0;rad<=2;rad++){
                int a=start[max(0,g-rad)],b=start[min(n,g+1+rad)];
                Trace local(data.wheel,r.x.substr(a,b-a));
                assert(local.ok);
                auto& s=local.at[j-a];
                assert(s.state==-1 || s.state==o.state);
                assert(!s.eleven || o.eleven);
                cout<<" "<<(s.state>=0)<<" "<<s.eleven;
            }
            cout<<"\n";
        }
    }
}
