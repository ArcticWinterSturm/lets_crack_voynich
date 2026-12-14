// Determinize the lattice lazily on the sequences of Latin differences.
// Count a start once even if many state paths or final lengths fit.
#include "wheel.hpp"
#include <map>
#include <fstream>

struct Step { int next=-1; int reached=0; };
struct Scanner {
    int length;
    vector<array<vector<int>,17>> moves;
    vector<array<Step,18>> cache;
    map<vector<int>,int> ids;
    vector<const vector<int>*> nodes;
    int intern(vector<int>& group){
        sort(group.begin(),group.end());
        group.erase(unique(group.begin(),group.end()),group.end());
        auto r=ids.emplace(group,ids.size());
        if(r.second){
            cache.emplace_back();
            nodes.push_back(&r.first->first);
        }
        return r.first->second;
    }
    explicit Scanner(const Lattice& lat):length(lat.n),moves(lat.n*136){
        vector<int> empty,first;
        intern(empty);
        for(int i=0;i<lat.n;i++)lat.visit(i,[&](const Edge& e,int j){
            moves[136*i+e.from][e.step%17].push_back(136*j+e.to);
        });
        for(int s=0;s<136;s++)if(lat.right[0][s])first.push_back(s);
        int start=intern(first);
        assert(start==1);
    }
    Step step(int id,int d){
        if(cache[id][d].next!=-1)return cache[id][d];
        vector<int> next;
        int far=0;
        for(int node:*nodes[id]){
            for(int r=d==17?0:d;r<=(d==17?16:d);r++){
                for(int target:moves[node][r]){
                    int j=target/136;
                    if(j==length)return cache[id][d]={0,length};
                    far=max(far,j);
                    next.push_back(target);
                }
            }
        }
        int p=intern(next);
        return cache[id][d]={p,far};
    }
    int reach(const vector<int>& book,int j){
        int id=1,best=0;
        while(id && j<int(book.size())){
            auto x=step(id,book[j++]);
            id=x.next;
            best=max(best,x.reached);
        }
        return best;
    }
};

int main(int argc,char** argv){
    ofstream hits;
    assert(argc==1 || argc==2);
    if(argc==2){hits.open(argv[1]);assert(hits.is_open());}
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    Wheel wheel(cin);
    int size;
    cin>>size;
    vector<vector<int>> books(size);
    for(auto& d:books){
        string seq;
        cin>>seq;
        assert(!seq.empty());
        d.push_back(17);
        for(int j=1;j<int(seq.size());j++)d.push_back((seq[j]-seq[j-1]+17)%17);
    }
    string name,x;
    int focus,expected;
    while(cin>>name>>x>>focus>>expected){
        assert(x.size()>=6);
        Lattice all(wheel,x),first(wheel,x.substr(0,6));
        if(!all.accepted()){
            assert(focus<0);
            cerr<<name<<" has no admissible path under this reader\n";
            continue;
        }
        assert(first.accepted());
        Scanner exact(all),prefix(first);
        if(focus>=0){
            assert(exact.reach(books[focus],expected)==all.n);
            cout<<"plant "<<name<<" "<<focus<<" "<<expected<<" "<<all.n<<"\n";
            continue;
        }
        for(int b=0;b<size;b++){
            const auto& d=books[b];
            int raw=0,live=0,finish=0,witness=-1;
            for(int j=0;j<int(d.size());j++){
                if(prefix.reach(d,j)<6)continue;
                raw++;
                int r=exact.reach(d,j);
                live+=r>=6;
                if(r==all.n){
                    if(!finish)witness=j;
                    if(hits.is_open())hits<<name<<"\t"<<b<<"\t"<<j<<"\n";
                    finish++;
                }
            }
            assert(raw>=live && live>=finish);
            cout<<name<<" "<<b<<" "<<all.n<<" "<<d.size()<<" "<<raw<<" "
                <<live<<" "<<finish<<" "<<witness<<"\n";
        }
        cout.flush();
    }
}
