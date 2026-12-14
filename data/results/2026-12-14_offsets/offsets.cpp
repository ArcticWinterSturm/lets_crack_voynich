// Index all places where an emission fits, then reuse that index across offsets.
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <iostream>
#include <set>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;

struct Arc { int s,t,d,j; };
struct Places {
    vector<pair<int,int>> small,full;
    static vector<pair<int,int>> locate(const string& w,const string& x){
        vector<pair<int,int>> result;
        for(int p=1-int(w.size());p<int(x.size());p++){
            int i=max(p,0),j=min(int(x.size()),p+int(w.size()));
            if(x.compare(i,j-i,w,i-p,j-i)==0)result.push_back({i,j});
        }
        return result;
    }
};

struct Search {
    int n,a,b;
    vector<vector<Arc>> spans;
    vector<bitset<136>> left,right;
    vector<vector<pair<int,int>>> next;
    set<string> found;
    Search(int len,int lo,int hi):n(len),a(lo),b(hi),spans(n),left(n+1),right(n+1),next(136*(hi-lo)){}
    void reset(){
        found.clear();
        for(auto& row:spans)row.clear();
        for(auto& row:next)row.clear();
        for(auto& v:left)v.reset();
        for(auto& v:right)v.reset();
        left[0].set();right[n].set();
    }
    void add(const vector<pair<int,int>>& places,int s,int t,int d){
        for(auto [i,j]:places)spans[i].push_back({s,t,d%17,j});
    }
    void walk(int v,int residue,array<char,17> code,int used,string word){
        if(v>=int(next.size())){
            found.insert(word);
            return;
        }
        for(auto [u,d]:next[v]){
            if(found.size()>=3)return;
            int y=(residue+d)%17;
            auto newcode=code;
            int count=used;
            if(!newcode[y])newcode[y]=char('A'+count++);
            walk(u,y,newcode,count,word+newcode[y]);
        }
    }
    string run(){
        for(int i=0;i<n;i++)if(left[i].any()){
            for(auto e:spans[i])if(left[i][e.s])left[e.j].set(e.t);
        }
        if(left[n].none())return "blocked";
        bool crosses=false;
        for(int i=n-1;i>=0;i--){
            for(auto e:spans[i])if(left[i][e.s] && right[e.j][e.t]){
                right[i].set(e.s);
                if((i<a && e.j>a) || (i<b && e.j>b))crosses=true;
                if(i>=a && e.j<=b)next[(i-a)*136+e.s].push_back({(e.j-a)*136+e.t,e.d});
            }
        }
        if(crosses)return "crossed";
        array<char,17> code{};
        code[0]='A';
        for(int s=0;s<136 && found.size()<3;s++)if(right[a][s])walk(s,0,code,1,"A");
        assert(!found.empty());
        if(found.size()>=3)return "many";
        if(found.size()==1)return *found.begin();
        return *found.begin()+","+*found.rbegin();
    }
};

string item(){
    string w;cin>>w;
    return w=="-"?"":w;
}
int main(){
    ios::sync_with_stdio(false);
    string head[68],inner[2][68][2],text;
    for(auto& w:head)w=item();
    for(auto& ring:inner)for(auto& cell:ring)for(auto& w:cell)w=item();
    cin>>text;
    assert(text.size()==65);
    unordered_map<string,Places> index;
    Search short_read(18,1,17),full_read(65,33,49);
    for(int a=0;a<68;a++)for(int b=0;b<68;b++){
        short_read.reset();full_read.reset();
        for(int s=0;s<136;s++){
            int g=s/2,last=s%2;
            for(int d=0;d<68;d++){
                int pos=(d+last*g)%68;
                const string& h=head[(d+68-(last?b:a))%68];
                for(int k=0;k<2;k++){
                    int slot=(pos+68-k*g)%68;
                    string w=h+inner[k][slot][!h.empty()];
                    if(!last && k && slot==11 && !h.empty())w+="e";
                    if(w.empty() || w.find('@')!=string::npos)continue;
                    auto p=index.try_emplace(w);
                    auto& places=p.first->second;
                    if(p.second){
                        places.small=Places::locate(w,text.substr(32,18));
                        places.full=Places::locate(w,text);
                    }
                    int t=2*(k?pos:(g+68-pos)%68)+k;
                    short_read.add(places.small,s,t,d);
                    full_read.add(places.full,s,t,d);
                }
            }
        }
        string one=short_read.run(),two=full_read.run();
        assert(two=="blocked" || one!="blocked");
        cout<<a<<"\t"<<b<<"\t"<<one<<"\t"<<two<<"\n";
    }
}
