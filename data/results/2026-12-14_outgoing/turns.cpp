// Index the next four input differences at every possible second q.
// Scan only buckets sharing a possible prefix, then check the full match.
#include "pairs.hpp"
#include "shifts.hpp"
string head[68], inner[2][68][2];
struct Arc { int end,d; string text; };
vector<Arc> stepper[136][7];
string target;
const int RAD=18, DEPTH=4, M=RAD*RAD*RAD*RAD;
vector<int> entries[M], diff, book;
int books=0;
vector<int> counts;
int depthPower[]={1,18,324,5832,104976};
int rule;
int paths;
Bits bit(int s){
    uint64_t v=1ULL<<(s%64);
    return s<64?Bits{v,0,0}:s<128?Bits{0,v,0}:Bits{0,0,v};
}
void explore(int origin,int s,int i,string& digits){
    for(auto& e:stepper[s][i]){
        digits.push_back('A'+e.d);
        int j=i+e.text.size();
        if(j>=int(target.size())){
            paths++;
            insert(2,0,digits,bit(origin));
            if(j==int(target.size())){
                string v(digits.rbegin(),digits.rend());
                insert(0,0,v,bit(e.end));
                v.pop_back();
                insert(1,0,v,bit(e.end));
            }
        }else explore(origin,e.end,j,digits);
        digits.pop_back();
    }
}
void prepare(int a,int b){
    trie.clear();
    trie.resize(3);
    paths=0;
    for(int s=0;s<136;s++){
        for(auto& v:stepper[s])v.clear();
        int last=s%2,g=s/2;
        for(int d=0;d<68;d++){
            const string& h=head[(d+68-(last?b:a))%68];
            for(int k=0;k<2;k++){
                int p=(d+last*g)%68;
                int r=(p+68-k*g)%68;
                string v=inner[k][r][!h.empty()];
                if(k==1 && r==11 && !last && !h.empty() && rule==2)v+="e";
                string w=h+v;
                if(w.empty() || w.find('@')!=string::npos)continue;
                int t=2*(k?p:(g+68-p)%68)+k;
                for(int i=0;i<int(target.size());i++){
                    int len=min(w.size(),target.size()-i);
                    if(w.compare(0,len,target,i,len)==0)stepper[s][i].push_back({t,d%17,w});
                }
            }
        }
    }
    string digits;
    for(int s=0;s<136;s++)explore(s,s,0,digits);
}
struct Result { int joined=0,loose=0,separate=0; };
void covered(int node,int h,int depth, Result& ans){
    if(depth==DEPTH || trie[node].hit){
        int n=depthPower[DEPTH-depth];
        for(int id=h*n;id<(h+1)*n;id++){
            for(int j:entries[id]){
                Set second{},first{},other{};
                if(!scan(diff,2,j,1,second))continue;
                scan(diff,0,j-1,-1,first);
                scan(diff,1,j-1,-1,other);
                if(!first[0].any() && !other[0].any())continue;
                if(j<=7 || (j>=7 && find(diff.begin()+j-7,diff.begin()+j,17)!=diff.begin()+j))
                    scan(diff,1,j-1,-1,first,true);
                ans.separate+=first[0].any();
                if(details.is_open())shifts_at(book[j],first[0],second[0]);
                bool hit=first[0].common(second[0]);
                ans.joined+=hit;
                if(hit)counts[book[j]]++;
                ans.loose+=other[0].common(second[0]);
            }
        }
        return;
    }
    for(int x=0;x<17;x++){
        int next=trie[node].next[x];
        if(next)covered(next,h*RAD+x,depth+1,ans);
    }
}
string readword(){
    string w;cin>>w;
    return w=="-"?"":w;
}
int main(int argc,char** argv){
    ios::sync_with_stdio(false);
    assert(argc==5 || argc==6);
    if(argc==6){details.open(argv[5],ios::binary);assert(details.is_open());}
    target=argv[1];
    assert(target=="qokeey" || target=="qokeedy");
    rule=stoi(argv[2]);
    for(auto& h:head)h=readword();
    for(auto& ring:inner)for(auto& cell:ring)for(auto& w:cell)w=readword();
    string seq;
    while(cin>>seq){
        book.insert(book.end(),seq.size(),books++);
        diff.push_back(17);
        for(int i=1;i<int(seq.size());i++)diff.push_back((seq[i]-seq[i-1]+17)%17);
    }
    for(int j=1;j<int(diff.size());j++)if(diff[j]!=17){
        int id=0;
        for(int i=0;i<DEPTH;i++)id=id*RAD+(j+i<int(diff.size())?diff[j+i]:17);
        entries[id].push_back(j);
    }
    for(int k=stoi(argv[3]);k<stoi(argv[4]);k++){
        int a=k/68,b=k%68;
        prepare(a,b);
        counts.assign(books,0);
        shifts.assign(books,ShiftCounts{});
        Result ans;
        covered(2,0,0,ans);
        assert(ans.joined<=ans.loose && ans.joined<=ans.separate);
        if(details.is_open()){
            for(int i=0;i<books;i++)assert(shifts[i][0]==uint32_t(counts[i]));
            details.write(reinterpret_cast<const char*>(shifts.data()),books*sizeof(ShiftCounts));
            assert(details);
        }
        cout<<a<<" "<<b<<" "<<paths<<" "<<ans.joined<<" "<<ans.loose<<" "<<ans.separate;
        for(int n:counts)cout<<" "<<n;
        cout<<"\n";
    }
}
