#include "wheel.hpp"

using Route=vector<int>;
using Options=array<vector<Arc>,136>;
struct Device {
    Options out;
    bool closed=false;
    bool possible[17]={};
    bool valid_end(int u,int j,int speed)const{
        if(!closed)return true;
        for(auto& a:out[u])if(a.text.front()=='q'&&(speed<0||(j+a.d-speed+68)%68<17))return true;
        return false;
    }
    explicit Device(const Graph& g) {
        for(auto& list:g.options) for(auto& a:list){out[a.s].push_back(a);if(a.text[0]=='q')possible[a.d%17]=true;}
    }
    void routes(const string& w,int i,int u,Route& path,map<Route,set<int>>& dest)const{
        if(i==int(w.size())){
            dest[path].insert(u);
            return;
        }
        for(auto& a:out[u]){
            if(w.compare(i,a.text.size(),a.text))continue;
            path.push_back(a.d);
            routes(w,i+a.text.size(),a.v,path,dest);
            path.pop_back();
        }
    }
    map<Route,set<int>> paths(const string& w)const{
        map<Route,set<int>> result;
        Route path;
        for(int s=0;s<136;s++)routes(w,0,s,path,result);
        return result;
    }
    void follow(const string& w,int i,int u,const Route& wanted,int k,Route& path,set<Route>& result,int left)const{
        if(k==int(wanted.size())){
            if(i!=int(w.size()))return;
            if(left>1) {
                follow(w,0,u,wanted,0,path,result,left-1);
                return;
            }
            for(auto& a:out[u])if(a.text.front()=='q'){
                path.push_back(a.d);
                result.insert(path);
                path.pop_back();
            }
            return;
        }
        for(auto& a:out[u]) {
            if(a.d%17!=wanted[k]||w.compare(i,a.text.size(),a.text))continue;
            path.push_back(a.d);
            follow(w,i+a.text.size(),a.v,wanted,k+1,path,result,left);
            path.pop_back();
        }
    }
    set<Route> equal(const string& w,int copies)const{
        auto initial=paths(w);
        set<Route> result;
        for(auto& [p,ends]:initial){
            Route second{0};
            int total=0;
            for(size_t i=0;i<p.size();i++){
                total+=p[i];
                if(i) second.push_back(p[i]%17);
            }
            second[0]=(p[0]-total%17+17)%17;
            if(!possible[second[0]])continue;
            Route path=p;
            for(int s:ends)follow(w,0,s,second,0,path,result,copies-1);
        }
        return result;
    }
    bool replay(const string& w,int i,int u,const Route& wanted,int k,int j,int speed)const{
        if(k==int(wanted.size()))return i==int(w.size())&&valid_end(u,j,speed);
        for(auto& a:out[u]){
            if(a.d%17!=wanted[k]||w.compare(i,a.text.size(),a.text))continue;
            int next=(j+a.d-speed+68)%68;
            if(speed>=0&&next>=17)continue;
            if(replay(w,i+a.text.size(),a.v,wanted,k+1,next,speed))return true;
        }
        return false;
    }
    bool readable(const string& w,int i,int u,int j,int speed)const{
        if(i==int(w.size()))return valid_end(u,j,speed);
        for(auto& a:out[u]){
            if(w.compare(i,a.text.size(),a.text))continue;
            int next=(j+a.d-speed+68)%68;
            if(speed>=0&&next>=17)continue;
            if(readable(w,i+a.text.size(),a.v,next,speed))return true;
        }
        return false;
    }
    bool twice(const string& w,const map<Route,set<int>>& paths,int speed,bool identical)const{
        for(auto& [p,ends]:paths){
            if(speed>=0){
                bool ok=true;
                for(int d:p) if((d-speed+84)%68>32){ok=false;break;}
                if(!ok)continue;
            }
            Route second{0};
            int total=0;
            for(size_t i=0;i<p.size();i++){
                total+=p[i];
                if(i) second.push_back(p[i]%17);
            }
            second[0]=(p[0]-total%17+17)%17;
            if(identical&&!possible[second[0]])continue;
            for(int j=0;j<(speed>=0?17:1);j++){
                int k=j;
                for(int d:p){
                    k=(k+d-speed+68)%68;
                    if(speed>=0&&k>=17)break;
                }
                if(speed>=0&&k>=17)continue;
                for(int s:ends){
                    if(identical?replay(w,0,s,second,0,k,speed):readable(w,0,s,k,speed))return true;
                }
            }
        }
        return false;
    }
};

// A second copy must start with the difference from the last letter
// back to the first letter. All later differences repeat unchanged.
int main(int argc,char** argv){
    if(argc!=4)return 1;
    Wheel wheel(argv[1]);
    for(int h=0;h<68;h++){
        Device reader(wheel.build(h,0,0));
        ifstream in(argv[2]);
        string word;
        int n;
        for(int i=0;i<3;i++){
            in>>word>>n;
            assert(in);
            auto paths=reader.paths(word);
            for(int copies=2;copies<=(i<2?3:2);copies++){
                auto choices=reader.equal(word,copies);
                ofstream file(string(argv[3])+"/"+to_string(h)+"-"+word+"-"+to_string(copies));
                assert(file);
                for(auto& seq:choices){
                    for(int d:seq)file<<d<<' ';
                    file<<'\n';
                }
            }
            for(int speed=-1;speed<68;speed++){
                reader.closed=true;
                bool sc=reader.twice(word,paths,speed,true);
                bool ac=sc||reader.twice(word,paths,speed,false);
                reader.closed=false;
                bool so=sc||reader.twice(word,paths,speed,true);
                bool ao=ac||so||reader.twice(word,paths,speed,false);
                cout<<h<<' '<<speed<<' '<<word<<' '<<n<<' '<<ao<<' '<<so<<' '<<ac<<' '<<sc<<'\n';
            }
        }
        cout.flush();
    }
}
