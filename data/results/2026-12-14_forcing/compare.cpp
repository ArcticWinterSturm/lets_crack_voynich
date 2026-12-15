#include "measure.hpp"

struct Writer {
    vector<int> choices[136][17];
    vector<double> weights[136][17];
    const Data& data;
    explicit Writer(const Data& in):data(in){
        array<int,256> frequency{};
        frequency.fill(1);
        for(auto& r:in.runs)for(unsigned char c:r.x)frequency[c]++;
        for(int id=0;id<int(in.wheel.edges.size());id++){
            const Edge& e=in.wheel.edges[id];
            double w=0;
            for(unsigned char c:e.w)w+=log(frequency[c]);
            choices[e.from][e.step%17].push_back(id);
            weights[e.from][e.step%17].push_back(exp(w/e.w.size()));
        }
        for(auto& row:choices)for(auto& v:row)assert(!v.empty());
    }
    string walk(int n,bool weighted,mt19937& rng)const{
        auto draw=[&](int limit){return uniform_int_distribution<int>(0,limit-1)(rng);};
        const auto& book=data.books[draw(data.books.size())];
        int i=1+draw(book.size()-n);
        int s=draw(136);
        string x;
        while(int(x.size())<n){
            int d=(book[i]-book[i-1]+17)%17;
            const auto& ids=choices[s][d];
            const auto& w=weights[s][d];
            int k=weighted?discrete_distribution<int>(w.begin(),w.end())(rng):draw(ids.size());
            const Edge& e=data.wheel.edges[ids[k]];
            x+=e.w.substr(x.empty()?draw(e.w.size()):0);
            s=e.to;
            i++;
        }
        x.resize(n);
        return x;
    }
};

int main(int argc,char** argv){
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    assert(argc==4);
    Data data(cin);
    string mode=argv[1];
    if(mode=="local"){
        for(auto& r:data.runs){
            Score local;
            for(int i=1;i<int(r.x.size());i++){
                int a=max(i-6,0),b=min(i+6,int(r.x.size()));
                Lattice lat(data.wheel,r.x.substr(a,b-a));
                if(lat.accepted())local.add(score(lat,i-a));
            }
            cout<<r.name<<" "<<r.band()<<" "<<r.ok<<" "<<r.x.size();
            r.original.write();local.write();cout<<"\n";
        }
    }else{
        assert(mode=="uniform" || mode=="weighted");
        Writer model(data);
        for(int j=stoi(argv[2]);j<stoi(argv[3]);j++){
            mt19937 rng(141210+1000*(mode=="weighted")+j);
            Score total;
            int runs=0;
            for(auto& r:data.runs)if(r.ok){
                string x=model.walk(r.x.size(),mode=="weighted",rng);
                Lattice test(data.wheel,x);
                assert(test.accepted());
                total.add(score(test));
                runs++;
            }
            cout<<mode<<" "<<j<<" "<<runs;total.write();cout<<"\n"<<flush;
        }
    }
}
