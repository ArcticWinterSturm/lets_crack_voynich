// Two fixed outer offsets. A state (g,l) is relative to inner pointer 3.
// Cache all possible steps by state. Only the next outer pointer depends on shift.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
constexpr int N=68;
struct Edge {
    int p, k, gap, origin, last;
    string word;
};
struct State {
    vector<Edge> edges;
    array<int,129> lo{};
};
State graph[N*N];
string pieces[3][N][2];
void prepare(){
    for(int ring=0;ring<3;ring++) for(auto& slot:pieces[ring]) for(auto& part:slot) {
        cin>>part;
        assert(cin);
        if(part=="-")part.clear();
    }
    for(int g=0;g<N;g++)for(int l=0;l<N;l++){
        auto& row=graph[g*N+l];
        for(int p=0;p<N;p++)for(int k=0;k<2;k++){
            const string& head=pieces[0][(p-l+N)%N][0];
            string w=head+pieces[1+k][(p-(k?g:0)+N)%N][!head.empty()];
            if(w.empty() || w.find('@')!=string::npos)continue;
            int a=k?0:p,b=k?p:g;
            row.edges.push_back({p,k,(b-a+N)%N,a,p-a,w});
        }
        sort(row.edges.begin(),row.edges.end(),[](auto& a,auto& b){return a.word[0]<b.word[0];});
        int i=0;
        for(int c=0;c<=128;c++){
            while(i<(int)row.edges.size() && row.edges[i].word[0]<c)i++;
            row.lo[c]=i;
        }
    }
}

struct Search {
    int shift[2];
    vector<int> states;
    int key[64]{};
    int dest(const Edge& e)const{
        return e.gap*N+(e.last+shift[e.k])%N;
    }
    void reachable(){
        bool seen[N*N]={true};
        states={0};
        for(size_t i=0;i<states.size();i++){
            for(const auto& e:graph[states[i]].edges){
                int t=dest(e);
                if(!seen[t]){
                    seen[t]=true;
                    states.push_back(t);
                }
            }
        }
    }
    bool walk(const string& word,int u,int origin,size_t pos,int step,int length,int copy,int copies){
        if(pos==word.size()){
            if(copy && step!=length)return false;
            if(copy+1==copies)return true;
            return walk(word,u,origin,0,0,step,copy+1,copies);
        }
        if(copy && step>=length)return false;
        int c=word[pos];
        const auto& row=graph[u];
        for(int i=row.lo[c];i<row.lo[c+1];i++){
            const Edge& e=row.edges[i];
            int symbol=(origin+e.p)%17;
            if(copy && symbol!=key[step])continue;
            if(word.compare(pos,e.word.size(),e.word))continue;
            if(!copy)key[step]=symbol;
            if(walk(word,dest(e),(origin+e.origin)%17,pos+e.word.size(),step+1,length,copy,copies))return true;
        }
        return false;
    }
    bool possible(const string& word,int count){
        assert(!word.empty() && word.size()<64);
        for(int u:states)if(walk(word,u,0,0,0,0,0,count))return true;
        return false;
    }
};
#ifndef EXTERNAL_SEARCH
int main(){
    prepare();
    int n,wanted;
    cin>>n>>wanted;
    vector<string> words(n);
    vector<int> reps(n);
    for(int i=0;i<n;i++)cin>>words[i]>>reps[i];
    Search m;
    for(int a=0;a<N;a++)for(int b=0;b<N;b++){
        if(wanted==1 && a!=b)continue;
        if(wanted==2 && (b!=52 || (a!=43 && a!=46)))continue;
        m.shift[0]=a;
        m.shift[1]=b;
        m.reachable();
        cout<<a<<' '<<b;
        for(int i=0;i<n;i++)cout<<' '<<m.possible(words[i],reps[i]);
        cout<<'\n';
    }
}
#endif
