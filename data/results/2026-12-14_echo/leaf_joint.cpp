#define EXTERNAL_SEARCH
#include "two.cpp"
#include <set>
#include <map>
using Input=vector<int>;
using Inputs=set<Input>;

struct Test:Search{
    // Test a suffix and permit the final emitted tile to continue outside it.
    bool ends(int u,const string& x,size_t i=0){
        if(i>=x.size())return true;
        auto& row=graph[u];
        int c=x[i];
        for(int p=row.lo[c];p<row.lo[c+1];p++){
            auto& e=row.edges[p];
            size_t len=min(e.word.size(),x.size()-i);
            if(!x.compare(i,len,e.word,0,len)&&ends(dest(e),x,i+len))return true;
        }
        return false;
    }
    vector<int> after(const string& s){
        vector<set<int>> found(s.size()+1);
        for(int u:states)for(auto& e:graph[u].edges){
            for(size_t n=1;n<=min(e.word.size(),s.size());n++)
                if(!s.compare(0,n,e.word,e.word.size()-n,n))found[n].insert(dest(e));
        }
        for(size_t j=1;j<s.size();j++)for(int u:found[j])for(auto& e:graph[u].edges)
            if(!s.compare(j,e.word.size(),e.word))found[j+e.word.size()].insert(dest(e));
        return {found.back().begin(),found.back().end()};
    }
    bool constrained(int u,int a,const string& w,const Input& input,int copy,int k,int i,const string& tail) {
        if(i==int(w.size())){
            if(k!=int(input.size()))return false;
            if(copy==1)return ends(u,tail);
            return constrained(u,a,w,input,copy-1,0,0,tail);
        }
        if(k>=int(input.size()))return false;
        int c=w[i];
        auto& row=graph[u];
        for(int p=row.lo[c];p<row.lo[c+1];p++){
            auto& e=row.edges[p];
            if((a+e.p)%17!=input[k]||w.compare(i,e.word.size(),e.word))continue;
            if(constrained(dest(e),(a+e.origin)%17,w,input,copy,k+1,i+e.word.size(),tail))return true;
        }
        return false;
    }
    void initial(int u,int a,const string& w,int i,int count,Input& inp,Inputs& result) {
        if(i==int(w.size())) {
            if(constrained(u,a,w,inp,count-1,0,0,"q")){
                Input rel=inp;
                for(auto& x:rel)x=(x-inp[0]+17)%17;
                result.insert(rel);
            }
            return;
        }
        int c=w[i];
        auto& row=graph[u];
        for(int p=row.lo[c];p<row.lo[c+1];p++){
            auto& e=row.edges[p];
            if(w.compare(i,e.word.size(),e.word))continue;
            inp.push_back((a+e.p)%17);
            initial(dest(e),(a+e.origin)%17,w,i+e.word.size(),count,inp,result);
            inp.pop_back();
        }
    }
    Inputs repeated(const string& w,int count){
        Inputs result;
        Input inp;
        for(int u:states)initial(u,0,w,0,count,inp,result);
        return result;
    }
    int test(const Inputs& words,const string& w,const string& left,const string& tail){
        auto src=left.empty()?states:after(left);
        int hit=0;
        for(const auto& key:words){
            bool ok=false;
            for(int u:src){
                for(int a=0;a<17;a++)if(constrained(u,a,w,key,1,0,0,tail)){ok=true;break;}
                if(ok)break;
            }
            hit+=ok;
        }
        return hit;
    }
    using Pattern=vector<pair<string,Input>>;
    bool extend(int u,int a,const Pattern& terms,size_t z,size_t j,int k){
        if(z==terms.size())return true;
        const auto& w=terms[z].first;
        const auto& key=terms[z].second;
        if(j==w.size()) {
            if(!key.empty()&&k!=int(key.size()))return false;
            return extend(u,a,terms,z+1,0,0);
        }
        if(!key.empty()&&k==int(key.size()))return false;
        int c=w[j];
        const auto& row=graph[u];
        for(int p=row.lo[c];p<row.lo[c+1];p++){
            const auto& e=row.edges[p];
            if(!key.empty()&&(a+e.p)%17!=key[k])continue;
            size_t len=e.word.size();
            if(z+1==terms.size())len=min(len,w.size()-j);
            if(w.compare(j,len,e.word,0,len))continue;
            if(extend(dest(e),(a+e.origin)%17,terms,z,j+len,k+1))return true;
        }
        return false;
    }
    bool fits(const Pattern& terms){
        for(int u:states){
            // The first input residue fixes the required absolute rotation.
            // Only spokes able to emit q need to be tried.
            int first=terms.front().second.front();
            for(int i=52;i<=54;i++){
                int a=(first-(u%68+i)%68+68)%17;
                if(extend(u,a,terms,0,0,0))return true;
            }
        }
        return false;
    }
    Inputs filter(const Inputs& words,const string& w,const string& left,const string& tail) {
        Inputs hit;
        for(auto& k:words)if(test({k},w,left,tail))hit.insert(k);
        return hit;
    }
    int join(const Inputs& aa,const Inputs& cc,bool list=false){
        const string A="qokeedy",C="qokeey";
        int n=0;
        for(auto& c:cc)for(auto& a:aa){
            set<int> first;
            for(int h:shift)for(int i=52;i<=54;i++)first.insert((c.back()+h+i)%17);
            for(int x:first){
                Input k=a;
                for(auto& l:k)l=(l+x)%17;
                if(!fits({{C,c},{C,c},{A,k}}))continue;
                if(!fits({{A,k},{A,k},{A,k},{"qotey",{}},{C,c},{C,c}}))continue;
                if(list){
                    cout<<shift[0]<<' '<<shift[1];
                    for(auto seq:{k,c}){
                        cout<<" [";
                        for(int t:seq)cout<<t<<' ';
                        cout<<"]";
                    }
                    cout<<'\n';
                }
                n++;
            }
        }
        return n;
    }
    void narrow(const Inputs& aa,const Inputs& cc){
        const string A="qokeedy",B="qokedy",C="qokeey";
        if(aa.empty()||cc.empty())return;
        auto bb=repeated(B,3);
        if(bb.empty())return;
        auto letter=[](const Input& v){string s;for(int z:v)s+=char(65+z);return s;};
        for(auto& c:cc)for(auto& a:aa){
            set<int> first;
            for(int h:shift)for(int i=52;i<=54;i++)first.insert((c.back()+h+i)%17);
            for(int x:first){
                Input k=a;
                for(auto& l:k)l=(l+x)%17;
                if(!fits({{C,c},{C,c},{A,k}}))continue;
                if(!fits({{A,k},{A,k},{A,k},{"qotey",{}},{C,c},{C,c}}))continue;
                bool extra=fits({{A,k},{"qotedy",{}},{A,k},{A,k},{C,c}});
                set<int> bt;
                for(int h:shift)for(int i=52;i<=54;i++)bt.insert((k.back()+h+i)%17);
                for(auto& b:bb)for(int y:bt){
                    Input t=b;
                    for(auto& j:t)j=(j+y)%17;
                    if(!fits({{A,k},{A,k},{B,t},{B,t},{A,k}}))continue;
                    vector<pair<string,Input>> blocks{{A,k},{B,t},{C,c}};
                    int score=0;
                    for(auto& u:blocks)for(auto& v:blocks)score+=fits({u,v});
                    cout<<shift[0]<<' '<<shift[1]<<' '<<letter(k)<<' '<<letter(t)<<' '<<letter(c)<<' '<<extra<<' '<<score<<'\n';
                }
            }
        }
    }
    bool separately(const string& left,const string& body) {
        auto src=left.empty()?states:after(left);
        for(int u:src)if(ends(u,body))return true;
        return false;
    }
    void run(bool aligned,const string& tail,int detail){
        const string A="qokeedy",C="qokeey";
        states.clear();
        for(int g=0;g<N;g++){
            states.push_back(g*N+shift[0]);
            if(shift[0]!=(g+shift[1])%N)states.push_back(g*N+(g+shift[1])%N);
        }
        if(aligned)states.push_back(0);
        if(!possible(C,2)||!possible(A,3))return;
        auto cc=repeated(C,2);
        if(cc.empty())return;
        auto aa=repeated(A,3);
        if(aa.empty())return;
        auto front=filter(aa,A,"keeochralar","q");
        auto back=filter(cc,C,"",tail);
        auto alt=filter(cc,C,"","qokallched");
        auto both=filter(back,C,"","qokallched");
        if(detail==2){join(aa,cc,true);return;}
        if(detail){narrow(front,both);return;}
        cout<<shift[0]<<' '<<shift[1]<<' '<<aa.size()<<' '<<cc.size()<<' '
            <<front.size()<<' '<<back.size()<<' '<<alt.size()<<' '<<both.size()<<' '
            <<join(aa,cc)<<' '<<join(front,back)<<' '<<join(front,alt)<<' '<<join(front,both)<<' '
            <<separately("keeochralar",A+"q")<<' '<<separately("",C+tail)<<' '
            <<separately("",C+"qokallched")<<' '<<test(aa,A,"eeochralar","q")<<' '
            <<test(cc,C,"","qet")<<' '<<test(cc,C,"","qe")<<'\n';
    }
};
#ifndef LEAF_LIBRARY
int main(int argc,char**argv){
    if(argc!=7)return 1;
    prepare();
    for(auto& row:graph)for(auto& e:row.edges)assert(e.word.find('q',1)==string::npos);
    for(int i=0;i<68;i++){
        auto& x=pieces[0][i][0];
        assert((!x.empty()&&x.front()=='q')==(i>=52&&i<=54));
    }
    Test test;
    for(int a=stoi(argv[1]);a<stoi(argv[2]);a++){
        for(int b=0;b<N;b++){
            if(stoi(argv[3])&&a!=b)continue;
            test.shift[0]=a;
            test.shift[1]=b;
            test.run(stoi(argv[4]),argv[5],stoi(argv[6]));
        }
        cout.flush();
    }
}
#endif
