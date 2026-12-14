// Maximize disjoint qok/qot switches on one continuous path per fragment.
// Coordinates relative to the preceding spoke. Read the compact slots directly.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
struct Edge { int next,step,ring; string w; };
struct Prev { int at,u; Edge arc; };
vector<Edge> rows[136][128];
using Scores=array<int,136>;

void prepare(){
    string slot[3][68][2];
    for(auto& ring:slot)for(auto& cell:ring)for(auto& w:cell){
        cin>>w; assert(cin);
        if(w=="-")w="";
    }
    for(int u=0;u<136;u++){
        int g=u/2,last=u%2;
        int original[]={last?(68-g)%68:0,last?0:g};
        for(int p=0;p<68;p++)for(int k=0;k<2;k++){
            const string& head=slot[0][(p+68-(last?32:13))%68][0];
            string w=head+slot[k+1][(p+68-original[k])%68][!head.empty()];
            if(w.empty()||w.find('@')!=string::npos)continue;
            int a=k?original[0]:p,b=k?p:original[1];
            rows[u][int(w.front())].push_back({2*((b-a+68)%68)+k,p,k+3,w});
        }
    }
}

int solve(const string& s,int mode,bool witness=false){
    int n=s.size();
    vector<Scores> dp(n+1);
    for(auto& r:dp)r.fill(-1);
    vector<array<Prev,136>> back(witness?n+1:0);
    for(int u=0;u<136;u++)if(mode!=2||u<2)dp[0][u]=0;
    if(!mode){
        for(int u=0;u<136;u++)for(auto& row:rows[u])for(auto& e:row){
            for(int j=1;j<int(e.w.size());j++){
                int len=int(e.w.size())-j;
                if(!s.compare(0,len,e.w,j,len))dp[len][e.next]=0;
            }
        }
    }
    for(int i=0;i<n;i++)for(int u=0;u<136;u++)if(dp[i][u]>=0){
        auto relax=[&](int j,const Edge& e,int extra){
            int score=dp[i][u]+extra;
            if(dp[j][e.next]>=score)return;
            dp[j][e.next]=score;
            if(witness)back[j][e.next]={i,u,e};
        };
        if(u==81&&(!s.compare(i,3,"qok")||!s.compare(i,3,"qot")))
            relax(i+3,{44,0,0,s.substr(i,3)},1);
        for(auto& e:rows[u][int(s[i])]){
            int len=e.w.size();
            if(!mode)len=min(len,n-i);
            if(!s.compare(i,len,e.w,0,len))relax(i+len,e,0);
        }
    }
    int u=max_element(dp[n].begin(),dp[n].end())-dp[n].begin();
    int best=dp[n][u];
    if(witness&&best>=0){
        assert(mode==1);
        vector<Edge> path;
        while(n){
            auto e=back[n][u];
            path.push_back(e.arc);
            u=e.u;n=e.at;
        }
        cout<<"path "<<u;
        reverse(path.begin(),path.end());
        for(auto& e:path){
            if(e.ring)cout<<' '<<e.step<<','<<e.ring;
            else cout<<" 16,4 0,"<<(e.w=="qok"?4:3)<<" 46,3";
        }
        cout<<'\n';
    }
    return best;
}
int main(){
    prepare();
    string loc,text;
    while(cin>>loc>>text){
        if(loc=="witness"){solve(text,1,true);continue;}
        cout<<solve(text,0)<<' '<<solve(text,1)<<' '<<solve(text,2)<<'\n';
    }
}
