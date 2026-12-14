#include "pairs.hpp"
using Count=array<int64_t,16>;
struct Tally{ Count reset{},loose{},joined{}; };
Tally measure(const string& seq,const array<int,17>& key,bool extra){
    int n=seq.size();
    vector<int> d(n);
    for(int i=1;i<n;i++)d[i]=(key[seq[i]-'A']-key[seq[i-1]-'A']+17)%17;
    Tally t;
    for(int j=1;j<n;j++){
        if(!trie[2].next[d[j]])continue;
        Set after{},before{},free{};
        if(!scan(d,2,j,1,after))continue;
        bool left=scan(d,0,j-1,-1,before);
        if(j<=7)left|=scan(d,1,j-1,-1,before,true);
        if(!left && !extra)continue;
        if(extra)scan(d,1,j-1,-1,free);
        for(int i=0;i<4;i++)if(before[i].any()||free[i].any()){
            for(int k=0;k<4;k++)if(after[k].any()){
                int b=i*4+k;
                t.joined[b]+=before[i].common(after[k]);
                if(extra){
                    t.reset[b]+=before[i].any();
                    t.loose[b]+=free[i].common(after[k]);
                }
            }
        }
    }
    return t;
}
void print(const string& name,const Count& c){
    cout<<name;
    for(auto x:c)cout<<" "<<x;
    cout<<"\n";
}
void add(Count& c,const Count& from){
    for(int i=0;i<16;i++)c[i]+=from[i];
}
int main(){
    ios::sync_with_stdio(false);
    int m,den,raw,trials;
    cin>>m>>den>>raw>>trials;
    Count observed;
    for(auto& x:observed)cin>>x;
    for(int i=0;i<m;i++){
        int s,f;string ds; Bits v;
        cin>>s>>f>>ds>>v.a>>v.b>>v.c;
        insert(s,f,ds,v);
    }
    vector<string> names,books;
    string name,seq;
    int64_t n=0;
    while(cin>>name>>seq){names.push_back(name);books.push_back(seq);n+=seq.size();}
    cout<<"letters "<<n<<" books "<<books.size()<<"\n";
    array<int,17> key;
    iota(key.begin(),key.end(),0);
    mt19937 gen(140650);
    Count rawOK{},unitOK{},over{},single{},allWithFree{},allReset{},maximum{},enough{},nonzero{};
    int complete=0, both=0;
    for(int rep=0;rep<=trials;rep++){
        if(rep)shuffle(key.begin(),key.end(),gen);
        Tally sum;
        int all=0;
        for(int k=0;k<int(books.size());k++){
            auto t=measure(books[k],key,!rep);
            add(sum.joined,t.joined);
            if(!rep){
                add(sum.reset,t.reset);add(sum.loose,t.loose);
                print(names[k],t.joined);
                bool ok=true;
                for(int i=0;i<16;i++){
                    int64_t need=observed[i]*int64_t(books[k].size());
                    assert(t.joined[i]<=t.reset[i] && t.joined[i]<=t.loose[i]);
                    rawOK[i]+=t.joined[i]*raw>=need;
                    unitOK[i]+=t.joined[i]*den>=need;
                    allWithFree[i]+=t.loose[i]*den>=need;
                    allReset[i]+=t.reset[i]*den>=need;
                    ok&=t.joined[i]*den>=need;
                }
                all+=ok;
            }
        }
        if(!rep){
            single=sum.joined;
            cout<<"books meeting all necessary bounds "<<all<<"\n";
            print("separate-states",sum.reset);print("free-first",sum.loose);print("joined",sum.joined);
            print("books-separate-units",allReset);print("books-free-units",allWithFree);
            print("books-raw",rawOK);print("books-units",unitOK);
        }else{
            bool full=true;
            for(int i=0;i<16;i++){
                over[i]+=sum.joined[i]>=single[i];
                maximum[i]=max(maximum[i],sum.joined[i]);
                nonzero[i]+=sum.joined[i]>0;
                bool pass=sum.joined[i]*den>=observed[i]*n;
                enough[i]+=pass;
                full&=pass;
            }
            complete+=full;
            both+=sum.joined[10]*den>=observed[10]*n && sum.joined[15]*den>=observed[15]*n;
        }
    }
    cout<<"random orders "<<trials<<"\n";
    print("at-least-project",over);
    print("positive",nonzero);
    print("maximum",maximum);
    print("orders-at-reference",enough);
    cout<<"orders meeting both long repeats "<<both<<" all sixteen "<<complete<<"\n";
}
