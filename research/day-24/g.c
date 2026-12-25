#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define NP 300
#define W 1000
#define R 12
static int cut[R][W][21],nc[R][W][21],nt[R][W][21];static float net[R][W][NP];
static unsigned long long S=99;static double U(){S^=S<<13;S^=S>>7;S^=S<<17;return (S>>11)/9007199254740992.0;}
static void load(char*n){FILE*f=fopen(n,"rb");size_t z=0;for(int r=0;r<R;r++){z+=fread(cut[r],sizeof cut[r],1,f);z+=fread(nc[r],sizeof nc[r],1,f);z+=fread(nt[r],sizeof nt[r],1,f);z+=fread(net[r],sizeof net[r],1,f);}fclose(f);if(z!=48)exit(1);}
typedef struct{double p,c200,c195,c190,t10,bad,all,net,mn;}O;
static O ev(int*b,int st){O o;memset(&o,0,sizeof o);o.mn=99;int n=0;double sp=0;for(int r=0;r<R;r++){sp=r%2?sp:0;for(int w=0;w<W;w+=st){double v=100;int a=1;for(int g=1;g<21;g++)if(b[g]){int c=cut[r][w][g];if(b[g]>c||(b[g]==c&&((w*7919+g*104729)%1000)/1000.<(double)nc[r][w][g]/(nt[r][w][g]+1)))v+=5*g-b[g];else a=0;}
 int lo=0,hi=NP;float*q=net[r][w];while(lo<hi){int m=(lo+hi)/2;if(q[m]>v+.01)hi=m;else lo=m+1;}double u=(double)(NP-lo)/NP,p=30+70*(1-u)/(1+2*u);o.p+=p;sp+=p;o.c200+=v>=200;o.c195+=v>=195;o.c190+=v>=190;o.t10+=u<.1;o.bad+=u>=.4;o.all+=a;o.net+=v;n++;}if(r%2){double q=sp/(2*((W+st-1)/st));if(q<o.mn)o.mn=q;}}
 o.p/=n;o.c200/=n;o.c195/=n;o.c190/=n;o.t10/=n;o.bad/=n;o.all/=n;o.net/=n;return o;}
static void show(int*b){O o=ev(b,1);printf("pts %.1f min %.1f >=200 %.0f%% >=195 %.0f%% >=190 %.0f%% top10 %.0f%% bad %.0f%% allwin %.0f%% net %.0f | ",o.p,o.mn,100*o.c200,100*o.c195,100*o.c190,100*o.t10,100*o.bad,100*o.all,o.net);int s=0;for(int g=20;g;g--)if(b[g]){printf("%d:%d ",g,b[g]);s+=b[g];}printf("=%d\n",s);}
int main(){load("all.bin");static int K[60][21];int nk=0;double lam[]={0,.05,.1,.2,.4,1};
 for(int L=0;L<6;L++)for(int t=0;t<5;t++){int b[21]={0};if(t<3){b[15]=37;b[8]=21;b[6]=17;b[4]=11;b[3]=8;b[2]=4;b[1]=2;}else if(t==3){b[20]=51;b[15]=38;b[3]=8;b[1]=3;}else{b[13]=31;b[14]=33;b[15]=36;}
  O o=ev(b,8);
#define F(o) ((1-lam[L])*o.p+lam[L]*100*o.c200)
  double cur=F(o),be=cur;int best[21];memcpy(best,b,84);for(int it=0;it<40000;it++){int n[21];memcpy(n,b,84);int k=1+U()*20,h=1+U()*20;double r=U();if(r<.55){int d=1+(int)(U()*(U()<.3?20:4));if(d>n[h])d=n[h];n[h]-=d;n[k]+=d;}else if(r<.7){int q=n[k];n[k]=n[h];n[h]=q;}else if(r<.85)n[k]=0;else n[k]+=1+(int)(U()*15);
   int s=0,bad=0;for(int g=1;g<21;g++){s+=n[g];if(n[g]&&n[g]>=5*g)bad=1;}if(s>100||bad)continue;double e=F(ev(n,8));double T=.8*(1-it/40000.)+.02;if(e>cur||U()<exp((e-cur)/T)){memcpy(b,n,84);cur=e;if(e>be){be=e;memcpy(best,b,84);}}}memcpy(K[nk++],best,84);}
 load("test.bin");for(int i=0;i<nk;i++){if(i%5==0)printf("--- lam %.2f\n",lam[i/5]);show(K[i]);}
 puts("--- given");char l[512];int b[21];while(fgets(l,512,stdin)){memset(b,0,84);char*p=strtok(l," \n");while(p){int g,x;if(sscanf(p,"%d:%d",&g,&x)==2)b[g]=x;p=strtok(0," \n");}show(b);}}
