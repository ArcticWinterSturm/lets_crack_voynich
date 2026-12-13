// q is always the first character of its emission. The search uses no spaces.
#define EXTERNAL_SEARCH
#include "two.cpp"
#include <map>
#include <set>
#include <functional>
using Key=vector<int>;
using Result=function<bool(int,int,const Key&)>;
const string A="qokeedy", B="qokedy", C="qokeey";

Key rotation(Key key){
    int a=key[0];
    for(int& i:key)i=(i-a+17)%17;
    return key;
}

struct Query : Search {
    // When spill is true the last step may cover part or all of a following tail.
    bool trace(int u,int a,const string& w,size_t j,Key& seq,const Key* required,
               const Result& accept,const string* spill=nullptr){
        if(j>=w.size())return (!required||seq.size()==required->size()) && accept(u,a,seq);
        if(required && seq.size()>=required->size())return false;
        int c=w[j];
        const State& row=graph[u];
        for(int i=row.lo[c];i<row.lo[c+1];i++){
            auto& e=row.edges[i];
            int symbol=(a+e.p)%17;
            if(required && symbol!=(*required)[seq.size()])continue;
            size_t len=min(e.word.size(),w.size()-j);
            if(w.compare(j,len,e.word,0,len))continue;
            int t=dest(e),b=(a+e.origin)%17;
            if(j+len==w.size() && spill){
                if(required && seq.size()+1!=required->size())continue;
                size_t extra=e.word.size()-len;
                size_t n=min(extra,spill->size());
                if(e.word.compare(len,n,*spill,0,n))continue;
                if(n==spill->size() || prefix(t,*spill,n))return true;
                continue;
            }
            if(len<e.word.size())continue;
            seq.push_back(symbol);
            bool ok=trace(t,b,w,j+len,seq,required,accept,spill);
            seq.pop_back();
            if(ok)return true;
        }
        return false;
    }
    bool prefix(int u,const string& w,size_t j){
        if(j>=w.size())return true;
        int c=w[j];
        const State& row=graph[u];
        for(int i=row.lo[c];i<row.lo[c+1];i++){
            auto& e=row.edges[i];
            size_t n=min(e.word.size(),w.size()-j);
            if(!w.compare(j,n,e.word,0,n) && prefix(dest(e),w,j+n))return true;
        }
        return false;
    }
    bool read(int s,int a,const string& word,const Key* key,const Result& fn){
        Key seq;
        return trace(s,a,word,0,seq,key,fn);
    }
    bool final(int s,int a,const string& word,const Key& key,const string& tail){
        Key seq;
        return trace(s,a,word,0,seq,&key,{},&tail);
    }
    map<int,bool> middle;
    bool bridge(int s){
        if(middle.count(s))return middle[s];
        return middle[s]=read(s,0,"qotey",nullptr,[&](int t,int b,const Key&){
            return read(t,b,C,nullptr,[&](int u,int c,const Key& key){
                return final(u,c,C,key,"otedyq");
            });
        });
    }
    void run(){
        middle.clear();
        reachable();
        if(!possible(A,3))return;
        set<Key> triple,both;
        for(int st:states)read(st,0,A,nullptr,[&](int s,int a,const Key& key){
            return read(s,a,A,&key,[&](int t,int b,const Key&){
                return read(t,b,A,&key,[&](int u,int,const Key&){
                    if(bridge(u))triple.insert(rotation(key));
                    return false;
                });
            });
        });
        if(triple.empty())return;
        for(int st:states)read(st,0,A,nullptr,[&](int s,int a,const Key& key){
            Key k=rotation(key);
            if(!triple.count(k)||both.count(k))return false;
            bool ok=read(s,a,A,&key,[&](int t,int b,const Key&){
                return read(t,b,B,nullptr,[&](int u,int c,const Key& other){
                    return read(u,c,B,&other,[&](int v,int d,const Key&){
                        return final(v,d,A,key,"ldy");
                    });
                });
            });
            if(ok)both.insert(k);
            return false;
        });
        for(auto& k:triple){
            bool che=false;
            if(both.count(k))for(int s:states){
                for(int a=0;a<17;a++)if(final(s,a,A,k,"che")){che=true;break;}
                if(che)break;
            }
            cout<<shift[0]<<' '<<shift[1]<<' '<<both.count(k)<<' '<<che<<' ';
            for(int i:k)cout<<char('A'+i);
            cout<<'\n';
        }
    }
};
int main(){
    prepare();
    for(auto& row:graph)for(auto& e:row.edges)assert(e.word.find('q',1)==string::npos);
    Query m;
    for(int a=0;a<68;a++)for(int b=0;b<68;b++){
        m.shift[0]=a;
        m.shift[1]=b;
        m.run();
    }
}
