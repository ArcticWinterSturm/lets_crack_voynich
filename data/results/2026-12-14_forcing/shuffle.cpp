#include "measure.hpp"
#include <map>

int main(int argc,char** argv){
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    assert(argc==2);
    string mode=argv[1];
    assert(mode=="all" || mode=="middle");
    mt19937 rng(mode=="all"?141400:141401);
    Data data(cin);
    for(const auto& r:data.runs)if(r.ok){
        unordered_map<string,Score> cache;
        cache[r.x]=r.original;
        int valid=0,changed=0;
        map<array<int,4>,int> counts;
        auto metrics=[](const Score& s){
            return array<int,4>{int(s.unique),int(s.delta),int(s.far),int(s.step)};
        };
        auto original=metrics(r.original);
        counts[original]++;
        for(int i=0;i<63;i++){
            auto words=r.groups;
            if(mode=="all")shuffle(words.begin(),words.end(),rng);
            else if(words.size()>3)shuffle(words.begin()+1,words.end()-1,rng);
            string x;
            for(const auto& word:words)x+=word;
            auto p=cache.find(x);
            if(p==cache.end()){
                Lattice lat(data.wheel,x);
                Score s;
                if(lat.accepted())s=score(lat);
                else s.n=-1;
                p=cache.emplace(x,s).first;
            }
            if(p->second.n<0)continue;
            valid++;
            changed+=x!=r.x;
            counts[metrics(p->second)]++;
        }
        cout<<r.name<<" "<<r.groups.size()<<" "<<r.original.n<<" "<<valid<<" "<<changed;
        for(int v:original)cout<<" "<<v;
        for(auto& row:counts){
            for(int v:row.first)cout<<" "<<v;
            cout<<" "<<row.second;
        }
        cout<<"\n";
    }
}
