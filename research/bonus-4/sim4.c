#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#define K 20
static uint64_t s0=88172645463325252ULL,s1=0x9E3779B97F4A7C15ULL;
static inline double U(){uint64_t a=s0,b=s1;s0=b;a^=a<<23;s1=a^b^(a>>17)^(b>>26);return ((s1+b)>>11)*(1.0/9007199254740992.0);}
// types: weight vectors w[1..K]
static double EQ[K+1]={0,.1934,.1792,.1629,.1439,.1216,.0951,.0641,.0316,.0077,.0005};
static double CL[K+1]={0,2.71,2.51,2.28,2.02,1.71,1.33,.90,.45,.11,.01};
static double GP[16]={0,.24,.21,.17,.14,.10,.07,.04,.02,.01,.004,.002,.001,.0005,.0002,.0001};
static double GR1[10]={0,.24,.21,.17,.14,.10,.07,.04,.02,.01};
double PW[8][101],PA[8][101];
double WL[9][46],WP=8;double T[4][K+1][6],T1[4][K+1];
static double rd1(int z,int k,int rnd,const int*h){return rnd==1?T1[z][k]:T[z][k][h[k]>5?5:h[k]];}
void dist(int t,int rnd,const int*h,double*w){ // unnormalised
  memset(w,0,sizeof(double)*(K+1));
  switch(t){
  case 0: memcpy(w,EQ,sizeof(double)*(K+1)); break;
  case 1: {double c=rnd==1?0:.25; for(int k=1;k<=10;k++){double s=h[k]>4?4:h[k]; w[k]=CL[k]*(1+c*(s-CL[k])); if(w[k]<0)w[k]=0;} } break;
  case 2: for(int k=1;k<=K;k++){double p=k<=12?pow(k,-.65):.08/pow(k-11,1.4),s; if(rnd==1)s=p; else{int c=h[k];double f=c==0?1.35:c==1?1.15:c==2?.55:.05/(c*c); s=p*pow(f,.85+.015*rnd); if(k<=6&&s<.02*p)s=.02*p;} w[k]=s;} break;
  case 3: if(rnd==1){for(int k=1;k<=9;k++)w[k]=GR1[k];} else {int n=0;for(int k=1;k<=K;k++)n+=h[k]; double p[16],s=0;for(int k=1;k<=15;k++){p[k]=.75*GP[k]+.25*h[k]/n;s+=p[k];} if(s>1)for(int k=1;k<=15;k++)p[k]/=s; int m=n-1;double pre=1;for(int k=1;k<=15;k++){double q=pow(1-p[k],m),wp=pre*q;double un=m*p[k]*pow(1-p[k],m-1);if(un>1)un=1;pre*=1-un;w[k]=wp*wp*wp*wp;}} break;
  case 4: for(int k=1;k<=K;k++){double b=k<=12?pow(k,-.72):.16/pow(k-10,1.35),m;int c=h[k]; if(rnd==1)m=k==1?.62:k<=4?.92:k<=10?1.18:.85; else{ if(c==0)m=k<=14?1.55:.75; else if(c==1)m=k<=9?1.08:.55; else if(c==2)m=k<=6?.42:.25; else m=k<=3?.18:.06; if(rnd>=14&&k>=6&&k<=16&&c==0)m*=1.25;} w[k]=b*m;} break;
  case 5: {int n=0;for(int k=1;k<=K;k++)n+=h[k]; double den=n+12.,lo=1,bs=-1;int b=1;for(int k=1;k<=K;k++){double l=14*(h[k]+.12)/den,e=exp(-l),sc=lo*e;if(sc>bs){bs=sc;b=k;}lo*=1-l*e;} w[b]=1;} break;
  case 6: if(rnd==1)memcpy(w,EQ,sizeof(double)*(K+1)); else {int k=1;while(h[k])k++; w[k]=1;} break; // lowest empty
  case 7: w[1]=w[2]=w[3]=1; break;
  case 8: w[1]=1; break;
  case 9: if(rnd==1)memcpy(w,EQ,sizeof(double)*(K+1)); else {int k=1;while(k<K&&h[k]!=1)k++; if(h[k]!=1)k=4; w[k]=1;} break; // copy last winner
  case 10: for(int k=1;k<=9;k++)w[k]=EQ[k]*(rnd==1?1:(h[k]==0?2.:h[k]==1?1.2:h[k]==2?.8:.4)); break; // eq tilt away from crowd
  case 11: w[1]=.25;w[2]=.2;w[3]=.16;w[4]=.12;w[5]=.09;w[6]=.06;w[7]=.05;w[8]=.03;w[9]=.02;w[10]=.02; break; // geometric
  case 12: for(int k=1;k<=9;k++)w[k]=EQ[k]*(rnd==1?1:(h[k]>=3?2.5:h[k]==2?1.4:h[k]==1?1.:.5)); break; // strong go-to-crowded (counter)
  case 17: if(rnd>1){for(int k=0;k<9;k++){double z=WL[k][0];for(int j=0;j<9;j++){int c=h[j+1]>4?4:h[j+1];z+=WL[k][1+j*5+c];} if(z<.0001)z=.0001; w[k+1]=pow(z*10,WP);} break;}
  case 14: case 15: case 16: {int z=t-14; for(int k=1;k<=K;k++)w[k]=rd1(z,k,rnd,h);} break;
  case 13: if(rnd==1)memcpy(w,EQ,sizeof(double)*(K+1)); else {int b=1;for(int k=2;k<=8;k++)if(h[k]>h[b])b=k; w[b]=1;} break; // most crowded number
  }
}
int samp(double*w){double t=0;for(int k=1;k<=K;k++)t+=w[k];double r=U()*t;for(int k=1;k<=K;k++){r-=w[k];if(r<0)return k;}return 1;}
// externally supplied candidate policy: table Q

void run(double*mix,int rooms,int me,uint64_t seed,double*wins,double*cnt,signed char*outH,signed char*outW,int*nout){
  s0^=seed*0x9E3779B97F4A7C15ULL; for(int i=0;i<20;i++)U();
  double cm[18];double a=0;for(int i=0;i<18;i++){a+=mix[i];cm[i]=a;}
  int no=0;
  for(int r=0;r<rooms;r++){
    int n=14+(int)(U()*3); int ty[16]; ty[0]=me; for(int i=1;i<n;i++){double x=U()*a;int t=0;while(t<17&&x>=cm[t])t++;ty[i]=t;}
    int h[101]={0};
    for(int rd=1;rd<=20;rd++){
      double W[18][K+1];int have[18]={0};int pk[16],nh[101]={0},oth[101]={0};
      for(int i=0;i<n;i++){int t=ty[i]; if(!have[t]){dist(t,rd,h,W[t]);have[t]=1;} pk[i]=samp(W[t]);nh[pk[i]]++; if(i)oth[pk[i]]++;}
      int w=0;for(int k=1;k<=K;k++)if(nh[k]==1){w=k;break;}
      for(int i=0;i<n;i++){cnt[ty[i]]+=1; if(pk[i]==w)wins[ty[i]]+=1;}
      if(outH){ signed char*H=outH+no*13; H[0]=rd; for(int k=1;k<=12;k++)H[k]=h[k]>5?5:h[k];
        signed char*Q=outW+no*12; int block=0; for(int k=1;k<=12;k++){Q[k-1]=(!block&&oth[k]==0); if(oth[k]==1)block=1;} no++; }
      memcpy(h,nh,sizeof h);
    }}
  if(nout)*nout=no;
}
