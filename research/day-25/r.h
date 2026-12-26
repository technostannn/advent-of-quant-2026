#include <bits/stdc++.h>
using namespace std;
static const char*G[12]={". 5 5 4 . . 3 3 5 5 . .","4 . 4 . 3 T 3 2 . 4 4 4","5 3 T . 3 2 2 3 2 . T 5","4 . . 3 1 . 1 1 3 3 . 3","4 . 2 1 P P . 2 . 3 . .","3 2 3 . P S S . . . . 3","2 2 3 . 1 S S 1 2 T 3 .","4 T . 2 . 1 2 . 2 2 3 .",". 4 3 2 . . 3 . 4 P P 4","5 4 3 T 3 . 3 . 4 P 4 .",". . 3 . 2 . . T 5 . . 5",". 5 5 4 . 3 . 4 5 . . 5"};
static int val[144];static bool blk[144],shed[144];static vector<int> nb[144];static int dsh[144];
typedef vector<int> Route; typedef mt19937_64 RNG;
static void init(){for(int y=0;y<12;y++)for(int x=0;x<12;x++){char c=G[y][2*x];int i=y*12+x;val[i]=isdigit(c)?c-'0':0;blk[i]=c=='T'||c=='P';shed[i]=c=='S';}
 for(int i=0;i<144;i++)if(!blk[i]){int x=i%12,y=i/12;if(x&&!blk[i-1])nb[i].push_back(i-1);if(x<11&&!blk[i+1])nb[i].push_back(i+1);if(y&&!blk[i-12])nb[i].push_back(i-12);if(y<11&&!blk[i+12])nb[i].push_back(i+12);}
 fill(dsh,dsh+144,99);queue<int>q;for(int i=0;i<144;i++)if(shed[i])dsh[i]=0,q.push(i);while(q.size()){int u=q.front();q.pop();for(int v:nb[u])if(dsh[v]>dsh[u]+1)dsh[v]=dsh[u]+1,q.push(v);}}
static string nm(int i){return string(1,'A'+i%12)+to_string(i/12+1);}
static string str(const Route&r){string s;for(int c:r)s+=nm(c)+" ";return s;}
static bool ok(const Route&r){if(r.empty()||r.size()>33||!shed[r.back()])return 0;set<int>s(r.begin(),r.end());if(s.size()!=r.size())return 0;for(size_t i=0;i<r.size();i++){if(blk[r[i]])return 0;if(i&&find(nb[r[i-1]].begin(),nb[r[i-1]].end(),r[i])==nb[r[i-1]].end())return 0;}return 1;}
struct N{float s,h;int p;short c;bitset<144> v;};
// w[t][c]; start step 0
static Route beam(const vector<array<float,144>>&w,int B,float*out=0,int T=32){
 static thread_local float U[34][144];for(int c=0;c<144;c++)U[T][c]=shed[c]?0:-1e9;
 for(int t=T-1;t>=0;t--)for(int c=0;c<144;c++){float b=shed[c]?0:-1e9;if(!blk[c])for(int d:nb[c])b=max(b,w[t+1][d]+U[t+1][d]);U[t][c]=b;}
 vector<vector<N>> L(T+1);float best=-1e9;int bt=0,bi=0;
 for(int c=0;c<144;c++)if(!blk[c]&&dsh[c]<=T){N n;n.s=w[0][c];n.h=n.s+U[0][c]*.8f;n.p=-1;n.c=c;n.v.reset();n.v[c]=1;L[0].push_back(n);}
 for(int t=0;t<=T;t++){auto&A=L[t];for(int i=0;i<(int)A.size();i++)if(shed[A[i].c]&&A[i].s>best)best=A[i].s,bt=t,bi=i;
  if(t==T)break;auto&X=L[t+1];X.reserve(A.size()*3);for(int i=0;i<(int)A.size();i++)for(int d:nb[A[i].c])if(!A[i].v[d]&&dsh[d]<=T-t-1){N n=A[i];n.p=i;n.c=d;n.s+=w[t+1][d];n.h=n.s+U[t+1][d]*.8f;n.v[d]=1;X.push_back(n);}
  if((int)X.size()>B){nth_element(X.begin(),X.begin()+B,X.end(),[](const N&a,const N&b){return a.h>b.h;});X.resize(B);}
  // dedupe same (cell,visited)
  sort(X.begin(),X.end(),[](const N&a,const N&b){return a.h!=b.h?a.h>b.h:a.c<b.c;});vector<N>Y;for(auto&n:X){bool d=0;for(int k=(int)Y.size()-1;k>=0&&k>(int)Y.size()-9&&Y[k].h==n.h;k--)if(Y[k].c==n.c&&Y[k].v==n.v){d=1;break;}if(!d)Y.push_back(n);}X.swap(Y);}
 Route r;for(int t=bt,i=bi;t>=0;t--){r.push_back(L[t][i].c);i=L[t][i].p;}reverse(r.begin(),r.end());if(out)*out=best;return r;}
struct Crowd{vector<Route>R;vector<double>W;double at[33][144],never[144],tot=0;
 void add(const Route&r,double w){R.push_back(r);W.push_back(w);}
 vector<array<float,144>> table(){memset(at,0,sizeof at);tot=0;for(size_t i=0;i<R.size();i++){tot+=W[i];for(size_t t=0;t<R[i].size();t++)at[t][R[i][t]]+=W[i];}
  vector<array<float,144>> w(33);for(int c=0;c<144;c++){double q=1;for(int t=0;t<33;t++){double a=at[t][c]/tot;double l=q-a;w[t][c]=val[c]*(l*l+l*a+a*a/3);q=l;}}return w;}};
static double score(const Route&r,const vector<array<float,144>>&w){double s=0;for(size_t t=0;t<r.size();t++)s+=w[t][r[t]];return s;}
static int solo(const Route&r){int s=0;for(int c:r)s+=val[c];return s;}
