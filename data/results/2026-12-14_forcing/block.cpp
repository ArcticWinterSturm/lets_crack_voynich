// Keep qokeey.chey.kal.chekeedy intact and vary the eight flanking groups.
#include "measure.hpp"
#include <map>

struct Check {
    int a,b;
    int seen=0;
    string patterns[2]={"ABCBDEFBEGH","ABCBDEFBABC"};
    const Lattice& lat;
    void walk(int i,int state,int residue, string pattern, array<char,17> code,int used){
        if(seen&4)return;
        if(i==b){
            if(pattern==patterns[0])seen|=1;
            else if(pattern==patterns[1])seen|=2;
            else seen|=4;
            return;
        }
        lat.visit(i,[&](const Edge& e,int j){
            if((state!=-1 && e.from!=state) || (seen&4))return;
            assert(j<=b);
            int next=(residue+e.step)%17;
            auto nextcode=code;
            int n=used;
            if(!nextcode[next])nextcode[next]=char('A'+n++);
            auto prefix=pattern+nextcode[next];
            // Every live edge is extendible to the end of the observation.
            if(patterns[0].compare(0,prefix.size(),prefix) &&
               patterns[1].compare(0,prefix.size(),prefix))seen|=4;
            else walk(j,e.to,next,prefix,nextcode,n);
        });
    }
    int result(){
        if(!lat.accepted())return -2;
        for(int p:{a,b}){
            bool skipped=false;
            for(int i=max(0,p-lat.wheel.width+1);i<p;i++)
                lat.visit(i,[&](const Edge&,int j){skipped|=j>p;});
            if(skipped)return -1;
        }
        array<char,17> code{};
        code[0]='A';
        walk(a,-1,0,"A",code,1);
        assert(seen);
        return (seen&4)?4:seen;
    }
    Check(int left,int right,const Lattice& graph):a(left),b(right),lat(graph){}
};

int main(){
    ios::sync_with_stdio(false);
    Data data(cin);
    auto it=find_if(data.runs.begin(),data.runs.end(),[](const Run& r){return r.name=="f111r.17.1";});
    assert(it!=data.runs.end());
    auto& groups=it->groups;
    string block="qokeeycheykalchekeedy";
    assert(groups.size()==12 && block==groups[5]+groups[6]+groups[7]+groups[8]);
    auto test=[&](string l,string r){
        Lattice lat(data.wheel,l+block+r);
        return Check(int(l.size())+3,int(l.size()+block.size())-2,lat).result();
    };
    cout<<"Codes -2 rejected, -1 optional endpoint, 1 or 2 one pattern, 3 both only, 4 other\n";
    for(int left=0;left<=5;left++){
        string l=accumulate(groups.begin()+5-left,groups.begin()+5,string());
        cout<<"original left "<<left<<" by right 0 to 3";
        for(int right=0;right<=3;right++){
            string r=accumulate(groups.begin()+9,groups.begin()+9+right,string());
            int outcome=test(l,r);
            if(left==5 && right==3)assert(outcome==3);
            cout<<" "<<outcome;
        }
        cout<<"\n";
    }
    vector<int> order{0,1,2,3,4,9,10,11};
    map<int,int> counts;
    int draws=0;
    map<pair<int,int>,array<int,3>> adjacent;
    do{
        string l,r;
        for(int i=0;i<5;i++)l+=groups[order[i]];
        for(int i=5;i<8;i++)r+=groups[order[i]];
        int outcome=test(l,r);
        draws++;
        counts[outcome]++;
        auto& m=adjacent[{order[4],order[5]}];
        m[0]++;m[1]+=outcome!=-2;m[2]+=outcome==3;
    }while(next_permutation(order.begin(),order.end()));
    cout<<"orders "<<draws<<" writable "<<draws-counts[-2]<<" both only "<<counts[3]<<"\n";
    for(auto& row:counts)cout<<"code "<<row.first<<" count "<<row.second<<"\n";
    for(auto& row:adjacent){
        auto v=row.second;
        cout<<"neighbors "<<groups[row.first.first]<<" "<<groups[row.first.second]
            <<" total writable both "<<v[0]<<" "<<v[1]<<" "<<v[2]<<"\n";
    }
}
