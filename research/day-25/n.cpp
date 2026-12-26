#include "r.h"
typedef vector<array<float,144>> W;
static RNG g(3);static normal_distribution<float> nd(0,1);static double U(){return (g()>>11)*0x1p-53;}
static W noisy(const W&w,float s,float st=0){array<float,144>f;for(auto&x:f)x=max(0.f,1+s*nd(g));W r=w;for(auto&a:r)for(int c=0;c<144;c++)a[c]*=f[c];if(st)for(int c=0;c<144;c++)r[0][c]+=st*nd(g);return r;}
static W disc(float d){W w(33);for(int t=0;t<33;t++)for(int c=0;c<144;c++)w[t][c]=val[c]*pow(d,t);return w;}
static Route rd(string l){Route r;stringstream q(l);string t;while(q>>t)r.push_back(t[0]-'A'+12*(atoi(t.c_str()+1)-1));return r;}
int main(int ac,char**av){init();int NR=atoi(av[1]);g.seed(atoi(av[2]));double lo=atof(av[3]),hi=atof(av[4]);int swx=ac>5?atoi(av[5]):0;double BS=ac>6?atof(av[6]):.3,SV=ac>7?atof(av[7]):.1,SH=ac>8?atof(av[8]):.1;
 vector<string>N;vector<Route>Q,first,deep;string l;
 {ifstream f("ai.txt");while(getline(f,l)){size_t p=l.find(' ');Route r=rd(l.substr(p));N.push_back(l.substr(0,p));Q.push_back(r);if(N.back()!="Pick"&&N.back()!="A3"&&N.back().find("deep")==string::npos&&N.back()!="GemF_L11"&&N.back()!="GemH_L3")first.push_back(r);}}
 {ifstream f("basic.txt");while(getline(f,l)){size_t p=l.find(' ');Route r=rd(l.substr(p));if(!ok(r))printf("BAD %s\n",l.c_str());N.push_back(l.substr(0,p));Q.push_back(r);first.push_back(r);}}
 {ifstream f("deep.txt");while(getline(f,l)){size_t p=l.find(' ');Route r=rd(l.substr(p));if(!ok(r))printf("BAD %s\n",l.c_str());N.push_back(l.substr(0,p));Q.push_back(r);deep.push_back(r);if(swx&&(l[p+1]=='A'&&l[p+2]=='1'||l.substr(p+1,3)=="D12"))for(int i=0;i<swx;i++)deep.push_back(r);}}
 {ifstream f("extra.txt");while(getline(f,l)){size_t p=l.find(' ');N.push_back(l.substr(0,p));Q.push_back(rd(l.substr(p)));}}
 N.push_back("I12");Q.push_back(rd("I12 I11 I10 I9 I8 J8 K8 K7 L7 L6 L5 L4 L3 L2 K2 J2 J1 I1 H1 G1 G2 G3 F3 E3 E4 D4 D5 C5 C6 C7 D7 E7 F7"));
 N.push_back("102");Q.push_back(beam(disc(1),20000));
 W w0=disc(1);auto samp=[&](const W&w,int n,float s,int B,float st){vector<Route>v;for(int i=0;i<n;i++)v.push_back(beam(noisy(w,s,st),B));return v;};
 auto jit=[&](const vector<Route>&b,int n){vector<Route>o;for(int i=0;i<n;i++){const Route&r=b[g()%b.size()];W w=disc(.99);for(int t=0;t<33;t++)for(int c=0;c<144;c++)w[t][c]*=max(0.f,1+.2f*nd(g));for(size_t t=0;t<r.size();t++)for(int d=-1;d<=1;d++)if((int)t+d>=0&&t+d<33)w[t+d][r[t]]+=1.2;o.push_back(beam(w,300));}return o;};
 vector<Route> hum=samp(w0,150,.6,30,3);for(auto&r:samp(disc(.93),100,.6,30,3))hum.push_back(r);
 vector<Route> solo_=samp(w0,150,.05,1500,.5),soloN=samp(w0,150,.25,300,2),ds;for(int i=0;i<150;i++)ds.push_back(samp(disc(.94+.05*U()),1,.2,300,2)[0]);
 vector<vector<Route>> Gp={deep,jit(deep,200),first,jit(first,80),solo_,soloN,ds,hum};
 double b0[]={0,0,.18,.10,.18,.14,.16,.24};
 auto put=[&](Crowd&C,const vector<Route>&v,double w){for(auto&r:v)C.add(r,w/v.size());};
 auto mix=[&](Crowd&c,double scale){double d=lo+(hi-lo)*U();vector<double>w(8);double s=0;for(int i=2;i<8;i++){gamma_distribution<double>G(b0[i]*12,1);s+=w[i]=G(g);}for(int i=2;i<8;i++)w[i]*=(1-d)/s;w[0]=d*.7;w[1]=d*.3;
   w[2]=BS*.75;w[3]=BS*.25;w[4]=SV*.7;w[5]=SV*.3;w[6]=w[7]=0;double dd=1-BS-SV;w[0]=dd*.7;w[1]=dd*.3;for(int i:{2,3,4,5}){gamma_distribution<double>G(12,1/12.);w[i]*=G(g);}
   auto pop=[&](const vector<Route>&v,double W){double z=0;vector<double>p(v.size());for(auto&x:p){gamma_distribution<double>G(.8,1);z+=x=G(g);}for(size_t i=0;i<v.size();i++)c.add(v[i],scale*W*p[i]/z);};
   pop(deep,w[0]);pop(first,w[2]);put(c,Gp[1],scale*w[1]);put(c,Gp[3],scale*w[3]);put(c,Gp[4],scale*w[4]);put(c,Gp[5],scale*w[5]);};
 double FR=getenv("FR")?atof(getenv("FR")):0;Route fr0;{ifstream f("fr.txt");string l;getline(f,l);fr0=rd(l);}vector<Route> frj=jit({fr0},40);
 vector<vector<Route>>Lk(2);for(int lv=0;lv<2;lv++)for(int k=0;k<60;k++){Crowd c;mix(c,1);if(lv)put(c,Lk[0],.5*U()+.2);for(auto&r:samp(c.table(),3,.1,800,1))Lk[lv].push_back(r);}
 vector<Crowd>Cs;vector<W>Ts;vector<vector<double>>V;map<string,double>st;
 for(int k=0;k<NR;k++){Crowd c;double sh=SH*2*U();mix(c,1-sh);put(c,Lk[0],sh*.65);put(c,Lk[1],sh*.35);{double fr=FR*2*U();if(fr>0){put(c,frj,fr*.5);c.add(fr0,fr*.5);}}Crowd d;discrete_distribution<int>D(c.W.begin(),c.W.end());for(int i=0;i<296;i++){d.add(c.R[D(g)],1);int s=d.R.back()[0],x=s%12,y=s/12;st[y<6?(x<6?"TL":"TR"):(x<6?"BL":"BR")]+=1./296/NR;}Cs.push_back(d);W t=d.table();Ts.push_back(t);vector<double>v;for(auto&r:d.R)v.push_back(score(r,t));sort(v.begin(),v.end());V.push_back(v);}
 for(auto&p:st)printf("%s %.0f%% ",p.first.c_str(),100*p.second);puts("");
 W A(33);for(auto&x:A)x.fill(0);for(auto&T:Ts)for(int s=0;s<33;s++)for(int c=0;c<144;c++)A[s][c]+=T[s][c]/NR;
 set<Route> have(Q.begin(),Q.end());for(int s=0;s<144;s++)if(!blk[s])for(int j=0;j<8;j++){W q=j?noisy(A,.06):A;for(int c=0;c<144;c++)if(c!=s)q[0][c]-=1000;Route r=beam(q,3000);if(have.insert(r).second){N.push_back("*");Q.push_back(r);}}
 struct R{double a,q,m,sc;int g8;size_t i;};vector<R>o;for(size_t i=0;i<Q.size();i++){vector<double>p;double sc=0;for(int k=0;k<NR;k++){double x=score(Q[i],Ts[k]);sc+=x/NR;double u=(V[k].end()-upper_bound(V[k].begin(),V[k].end(),x))/296.;p.push_back(30+70*(1-u)/(1+2*u));}sort(p.begin(),p.end());int g8=0;for(double x:p)g8+=x>=80;o.push_back({accumulate(p.begin(),p.end(),0.)/NR,p[NR/10],p[0],sc,100*g8/NR,i});}
 sort(o.begin(),o.end(),[](const R&a,const R&b){return a.a>b.a;});map<int,int>sn;int n=0;
 for(auto&x:o){bool nam=N[x.i]!="*";if(nam||(sn[Q[x.i][0]]++<1&&n++<12))printf("%-12s avg %.1f p10 %.1f min %.1f 80+ %d%% keep %.1f solo %d | %s\n",N[x.i].c_str(),x.a,x.q,x.m,x.g8,x.sc,solo(Q[x.i]),str(Q[x.i]).c_str());}
}
