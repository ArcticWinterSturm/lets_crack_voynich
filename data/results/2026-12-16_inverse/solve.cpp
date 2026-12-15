// I534. Enumerate ring 4 and propagate necessary conditions on a packed outer track.
#include <algorithm>
#include <array>
#include <cassert>
#include <bitset>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
using P=bitset<128>;
using Mask=unsigned;
using Track=array<int,68>;
using Domain=array<P,68>;
struct Word {
    string text;
    int count;
    P third;
    array<int,25> fourth;
};
struct Cell {int word,atom;string tail;};
struct Matching { int value=0; vector<int> chosen; };
vector<Cell> inner;
vector<int> part[30], endings[7];
map<string,int> prefix;
vector<Word> obs[8];
vector<int> valid3[8],valid4[8];
vector<P> owners;
int total=0,best=-1,nopt=0,perfect=0,remain=0;
array<int,7> winner;
Track besttrack;
int bestphase,beststart;
unordered_map<string,Matching> cached[8];
set<string> contacts[8][256];
int gid(int s,int q,int layer) {return (q+4*layer+8-s)%8;}

bool augment(int i, const vector<Mask>& a, int* who, Mask& seen) {
    for(Mask m=a[i]&~seen;m;m&=m-1) {
        int j=__builtin_ctz(m);
        if(seen&(1u<<j)) continue;
        seen|=1u<<j;
        if(who[j]<0 || augment(who[j],a,who,seen)) {who[j]=i;return true;}
    }
    return false;
}
Matching greedy(const vector<Mask>& a,int g,const vector<int>& ids){
    int who[17];fill_n(who,17,-1);
    Matching result;
    for(int i=0;i<int(a.size());i++) {
        Mask seen=0;
        if(a[i] && augment(i,a,who,seen)){
            result.value+=obs[g][ids[i]].count;
            result.chosen.push_back(ids[i]);
            if(result.chosen.size()==17)break;
        }
    }
    return result;
}
const Matching& match4(int g,const Track& tr,int q) {
    string key;
    for(int j=17*q;j<17*q+17;j++)key+=char(tr[j]);
    auto& cache=cached[g];
    auto it=cache.find(key);
    if(it!=cache.end())return it->second;
    vector<Mask> a;
    for(int id:valid4[g]){
        Mask m=0;
        for(int j=0;j<17;j++)if(obs[g][id].fourth[int(key[j])]>=0)m|=1u<<j;
        a.push_back(m);
    }
    return cache.emplace(key,greedy(a,g,valid4[g])).first->second;
}
P possible(const Word& w,int which,int cell) {
    if(which==0)return w.third;
    P b;
    if(w.fourth[cell]>=0)b.set(w.fourth[cell]);
    return b;
}
bool complete(vector<Mask> a,int removeWord=-1,int removeRay=-1){
    int who[17];fill_n(who,17,-1);
    if(removeRay>=0)for(auto& x:a)x&=~(1u<<removeRay);
    for(int i=0;i<int(a.size());i++)if(i!=removeWord){
        Mask seen=0;
        if(!augment(i,a,who,seen))return false;
    }
    return true;
}
// Restrict each ray to prefixes allowed by some saturating matching in each layer.
bool restrict_rays(int s,const Track& tr,Domain& d,bool record=false) {
    for(int layer=0;layer<2;layer++)for(int q=0;q<4;q++){
        int g=gid(s,q,layer);
        const auto& v=obs[g];
        vector<Mask> a(v.size());
        for(int i=0;i<int(v.size());i++)for(int j=0;j<17;j++){
            int t=q*17+j;
            if((d[t]&possible(v[i],layer,tr[t])).any())a[i]|=1u<<j;
        }
        if(!complete(a))return false;
        for(int j=0;j<17;j++){
            int t=17*q+j;
            P ok;
            if(v.size()<17 && complete(a,-1,j))ok=d[t];
            for(int i=0;i<int(v.size());i++)if((a[i]&(1u<<j)) && complete(a,i,j)){
                P p=d[t]&possible(v[i],layer,tr[t]);
                ok|=p;
                if(record && layer==1 && p.any()){
                    int z=v[i].fourth[tr[t]];
                    assert(z>=0);
                    for(int o=0;o<30;o++)if(owners[z][o]){
                        contacts[g][i].insert(to_string(o)+"/"+to_string(inner[tr[t]].word));
                    }
                }
            }
            d[t]&=ok;
            if(d[t].none())return false;
        }
    }
    return true;
}
bool pack(int phase,const Track& tr,int s,Domain d) {
    int ray[112];fill_n(ray,112,-1);
    for(int j=0;j<68;j++)ray[((2*((j+68-phase)%68)+1)*112)/136]=j;
    array<bitset<112>,30> allowed;
    for(auto& x:allowed)x.set();
    int must[112];fill_n(must,112,-1);
    while(true){
        auto old=d;
        bool changed=false;
        Domain next{};
        int unique[112];fill_n(unique,112,-1);
        for(int i=0;i<30;i++){
            int n=part[i].size();
            bitset<112> all;all.set();
            for(int b=0;b<112;b++)if(allowed[i][b]){
                bool ok=true;
                for(int k=0;k<n;k++){
                    int x=(b+k)%112,r=ray[x];
                    if((must[x]!=-1 && must[x]!=i)||(r>=0 && !d[r][part[i][k]])){ok=false;break;}
                }
                if(!ok){allowed[i].reset(b);continue;}
                bitset<112> covers;
                for(int k=0;k<n;k++){
                    int x=(b+k)%112,r=ray[x];
                    if(r>=0)next[r].set(part[i][k]);
                    covers.set(x);
                    if(unique[x]==-1)unique[x]=i;
                    if(unique[x]!=i)unique[x]=-2;
                }
                all&=covers;
            }
            if(allowed[i].none())return false;
            for(int x=0;x<112;x++)if(all[x]){
                if(must[x]>=0 && must[x]!=i)return false;
                if(must[x]<0){must[x]=i;changed=true;}
            }
        }
        for(int x=0;x<112;x++){
            if(unique[x]==-1)return false;
            if(unique[x]>=0 && must[x]<0){must[x]=unique[x];changed=true;}
        }
        for(int i=0;i<30;i++){
            for(int x=0;x<112;x++)if(must[x]==i){
                for(int b=0;b<112;b++)if(allowed[i][b] && (112+x-b)%112>=int(part[i].size())){
                    allowed[i].reset(b);changed=true;
                }
            }
        }
        d=next;
        if(d!=old && !restrict_rays(s,tr,d))return false;
        if(d==old && !changed)break;
    }
    bool ok=restrict_rays(s,tr,d,true);
    assert(ok);
    return ok;
}
void solve(array<int,7> order){
    vector<int> tape;
    for(int i:order)for(int c:endings[i])tape.push_back(c);
    assert(tape.size()==25);
    for(int shift=0;shift<68;shift++){
        Track tr;
        for(int j=0;j<68;j++)tr[(j+shift)%68]=tape[(2*j+1)*25/136];
        for(int s=0;s<8;s++){
            int val=0;
            for(int q=0;q<4;q++){
                int g=gid(s,q,0);
                for(int i=0;i<min(17,int(valid3[g].size()));i++)val+=obs[g][valid3[g][i]].count;
                val+=match4(gid(s,q,1),tr,q).value;
            }
            if(val>best){
                best=val;nopt=0;winner=order;bestphase=shift;beststart=s;besttrack=tr;
            }
            if(val==best)nopt++;
            if(val!=total)continue;
            perfect++;
            Domain d;
            for(auto& a:d)a.set();
            if(!restrict_rays(s,tr,d))continue;
            Mask phases=0;
            // Another 17 row places merely relabel 28 outer UNIT positions.
            for(int p=0;p<17;p++)if(pack(p,tr,s,d))phases|=1u<<p;
            if(!phases)continue;
            remain++;
            cout<<"S ";
            for(int a:order)cout<<a;
            cout<<" "<<shift<<" "<<s<<" "<<phases<<"\n";
        }
    }
}
int main(){
    vector<string> third;
    for(int i=0;i<55;i++){
        string line;getline(cin,line);
        istringstream input(line);
        vector<string> u;
        string x;while(input>>x)u.push_back(x);
        assert(!u.empty());
        for(int j=0;j<int(u.size());j++){
            string w;
            for(int k=(i<30?0:j);k<(i<30?j+1:int(u.size()));k++)w+=u[k];
            if(i<30){
                int z=prefix.emplace(w,prefix.size()).first->second;
                if(z==int(owners.size()))owners.emplace_back();
                owners[z].set(i);
                part[i].push_back(z);
            }else if(i<48)third.push_back(w);
            else{endings[i-48].push_back(inner.size());inner.push_back({i-48,j,w});}
        }
    }
    assert(inner.size()==25 && prefix.size()<=128);
    for(int g=0;g<8;g++){
        int n;cin>>n;
        for(int i=0;i<n;i++){
            Word w;w.fourth.fill(-1);
            cin>>w.text>>w.count; total+=w.count;
            auto split=[&](const string& x){
                if(w.text.size()<=x.size() || w.text.compare(w.text.size()-x.size(),x.size(),x))return -1;
                auto it=prefix.find(w.text.substr(0,w.text.size()-x.size()));
                return it==prefix.end()?-1:it->second;
            };
            for(auto& x:third){int p=split(x);if(p>=0)w.third.set(p);}
            for(int j=0;j<25;j++)w.fourth[j]=split(inner[j].tail);
            obs[g].push_back(w);
        }
        sort(obs[g].begin(),obs[g].end(),[](const Word& a,const Word& b){
            return a.count!=b.count?a.count>b.count:a.text<b.text;
        });
        for(int i=0;i<n;i++){
            auto& w=obs[g][i];
            if(w.third.any())valid3[g].push_back(i);
            if(*max_element(w.fourth.begin(),w.fourth.end())>=0)valid4[g].push_back(i);
        }
    }
    assert(cin && total>0);
    array<int,7> order={0,1,2,3,4,5,6};
    do{solve(order);}while(next_permutation(order.begin()+1,order.end()));
    cout<<"B "<<total<<" "<<best<<" "<<nopt<<" "<<perfect<<" "<<remain<<" ";
    for(int a:winner)cout<<a;
    cout<<" "<<bestphase<<" "<<beststart<<"\n";
    for(int q=0;q<4;q++){
        int g=gid(beststart,q,0);
        for(int i=0;i<min(17,int(valid3[g].size()));i++)cout<<"K "<<g<<" "<<obs[g][valid3[g][i]].text<<"\n";
        g=gid(beststart,q,1);
        for(int i:match4(g,besttrack,q).chosen)cout<<"K "<<g<<" "<<obs[g][i].text<<"\n";
    }
    if(remain)for(int g=0;g<8;g++)for(int i=0;i<min(17,int(obs[g].size()));i++)if(!contacts[g][i].empty()){
        cout<<"C "<<g<<" "<<obs[g][i].text;
        for(auto& a:contacts[g][i])cout<<" "<<a;
        cout<<"\n";
    }
}
