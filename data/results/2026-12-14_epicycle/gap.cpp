#include "wheel.hpp"

// Independent forward check. The mask at a state records the possible
// positions inside the window after consuming an observed prefix.
struct Reader {
    Moves options;
    explicit Reader(Graph& graph,int speed) {
        for(auto& list:graph.options)for(auto a:list){
            a.d=(a.d-speed+102)%68-34;
            if(abs(a.d)<=16)options.at(a.text.front()).push_back(a);
        }
    }
    // A fragment may begin or end inside a movement.
    bool fragment(const string& x)const{
        vector<array<Bits,states>> at(x.size()+1);
        for(auto& list:options)for(auto& a:list){
            if(a.text=="~")continue;
            for(size_t j=0;j<a.text.size();j++){
                size_t n=min(x.size(),a.text.size()-j);
                if(x.compare(0,n,a.text,j,n))continue;
                if(n==x.size())return true;
                at[n][a.v]|=a.d<0?(full>>-a.d):(full<<a.d)&full;
            }
        }
        for(size_t i=1;i<x.size();i++){
            for(auto& a:options.at(x[i])){
                Bits p=at[i][a.s];
                size_t n=min(x.size()-i,a.text.size());
                if(!p||x.compare(i,n,a.text,0,n))continue;
                p=a.d<0?(p>>-a.d):(p<<a.d)&full;
                if(p&&i+n==x.size())return true;
                at[i+n][a.v]|=p;
            }
        }
        return false;
    }
    int read(const string& x)const{
        vector<array<Bits,states>> at(x.size()+1);
        at[0].fill(full);
        for(size_t i=0;i<x.size();i++){
            for(auto& a:options.at(x[i])){
                Bits p=at[i][a.s];
                if(!p||x.compare(i,a.text.size(),a.text))continue;
                at[i+a.text.size()][a.v]|=a.d<0?(p>>-a.d):(p<<a.d)&full;
            }
        }
        Bits result=0;
        for(auto& a:options.at('q')){
            Bits p=at.back()[a.s];
            result|=a.d<0?(p>>-a.d):(p<<a.d)&full;
        }
        return __builtin_popcount(result);
    }
};
int main(int argc,char** argv){
    if(argc!=4)return 1;
    Wheel wheel(argv[1]);
    ifstream samples(argv[2]),rules(argv[3]);
    vector<string> data;
    string word;
    while(samples>>word)data.push_back(word);
    assert(!data.empty());
    int id,h,a,r,s;
    while(rules>>id>>h>>a>>r>>s){
        auto graph=wheel.build(h,r,s,true);
        Reader reader(graph,a);
        cout<<id;
        for(auto& w:data)cout<<' '<<(w.front()=='!'?int(reader.fragment(w.substr(1))):reader.read(w));
        cout<<'\n'<<flush;
    }
}
