// Given a seven-character window, list the minimal sets of arrows it needs.
// A global quarter rotation lets us set the first destination quadrant to zero.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <string>
#include <vector>
using namespace std;
struct Edge { int t,d; string w; };
vector<Edge> edges[136][26];
using Masks=vector<int>;
void add(Masks& a,int m) {
    for(int k:a) if((k&m)==k) return;
    a.erase(remove_if(a.begin(),a.end(),[m](int k){return (k&m)==m;}),a.end());
    a.push_back(m);
}
int rot[4][65536];
struct Node {
    bool ready=false;
    array<Masks,17> from;
};
// A suffix starts at an edge boundary. Its last emission may extend beyond it.
map<string,array<Node,136>> memo;
Node& solve(int s,const string& w) {
    Node& n=memo[w][s];
    if(n.ready) return n;
    n.ready=true;
    for(auto& e:edges[s][w[0]-'a']){
        int k=min(w.size(),e.w.size());
        if(w.compare(0,k,e.w,0,k)) continue;
        if(k==int(w.size())){
            for(int x=0;x<17;x++) add(n.from[x],1<<((x+e.d)%68/17));
        }else{
            auto& tail=solve(e.t,w.substr(k));
            for(int x=0;x<17;x++){
                int y=(x+e.d)%68,q=y/17;
                for(int m:tail.from[y%17]) add(n.from[x],(1<<q)|rot[q][m]);
            }
        }
    }
    return n;
}
int main(){
    for(int r=0;r<4;r++) for(int m=1;m<65536;m++){
        int i=__builtin_ctz(m);
        rot[r][m]=rot[r][m&(m-1)]|(1<<(4*((i/4+r)%4)+(i%4+r)%4));
    }
    int ne,nw;
    cin>>ne>>nw;
    while(ne--){
        int s,t,d;string z;
        cin>>s>>t>>d>>z;
        assert(z[0]>='a'&&z[0]<='z'&&d>=0&&d<68);
        edges[s][z[0]-'a'].push_back({t,d,z});
    }
    while(nw--){
        string w;cin>>w;
        assert(w.size()==7&&w[0]=='q');
        Masks ans;
        // The first destination is arbitrary. No incoming arrow is charged.
        for(int s=0;s<136;s++) for(auto& e:edges[s]['q'-'a']){
            int k=min(w.size(),e.w.size());
            if(w.compare(0,k,e.w,0,k)) continue;
            if(k==7) add(ans,0);
            else for(auto& a:solve(e.t,w.substr(k)).from)
                for(int m:a) for(int r=0;r<4;r++) add(ans,rot[r][m]);
        }
        cout<<w;
        sort(ans.begin(),ans.end());
        for(int m:ans) cout<<' '<<m;
        cout<<'\n';
        if(memo.size()>500) memo.clear();
    }
}
