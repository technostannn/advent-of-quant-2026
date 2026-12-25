// usage: ./w worlds seed  scenario weights...
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#ifndef SDL
#define SDL .06
#endif
#define NP 300
#define W 1000
typedef unsigned long long u64; static u64 S=88172645463325252ULL;
static inline double U(){S^=S<<13;S^=S>>7;S^=S<<17;return (S>>11)*(1.0/9007199254740992.0);}
static double N(){return sqrt(-2*log(U()+1e-300))*cos(6.283185307*U());}
static int B[NP][21]; static int cut[W][21],ncut[W][21],ntie[W][21]; static float net[W][NP]; // sorted
static double wt[16]; int NT;
static void norm(int*b){int s=0;for(int g=1;g<21;g++)s+=b[g];while(s>100){int g=1+(int)(U()*20);if(b[g]>0){b[g]--;s--;}}}
static void norm2(int*b){int s=0,hi=0;for(int g=1;g<21;g++)s+=b[g];while(s>100){int g=0;for(int k=1;k<21;k++)if(b[k]>b[g]||!g)g=k;int k=1+(int)(U()*20);if(b[k]>1){b[k]--;s--;}else if(U()<.2){b[g]--;s--;}}(void)hi;if(s>=88&&s<100){int g=0;for(int k=1;k<21;k++)if(b[k]&&(U()<.4||!g))g=k;while(s<100&&b[g]+1<5*g){b[g]++;s++;}}}
static double lev;
static int L4[4][400][42],n4[4];
static void addsh(const int*e,int len,int*b){ // jitter gifts keep fraction
 double nf=1+1.6*lev+.05*N();for(int i=0;i+1<len&&e[i];i+=2){int g=e[i];double f=(double)e[i+1]/(5*g);double r=U();int h=g;if(r<STAY)h=g;else h=g+(U()<.5?-1:1)*(U()<.7?1:2);if(h<1)h=1;if(h>20)h=20;if(b[h]&&h>1)h--;if(b[h])continue;int x=(int)lround(5*h*f*nf);if(h==g&&U()<.5)x=e[i+1];if(x<1)x=1;if(x>=5*h)x=5*h-1;b[h]=x;}
 norm2(b);}
 // world mean bid fraction shift
static int pickbig(){double r=U();static const double p[]={0,0,0,0,0,0,0,0,0,0,0,.02,.02,.05,.08,.09,.13,.22,.18,P19,.08};for(int g=11;g<21;g++){r-=p[g];if(r<0)return g;}return 17;}
static int roundish(double x){int k=(int)lround(x);if(U()<.35){k=(int)(5*lround(x/5));if(U()<.5)k++;}return k<1?1:k;}
static void gen(int t,int*b){memset(b,0,84);int s=0;
 if(t==0){int g=pickbig();double f=.645+lev+.05*N();int x=roundish(5*g*f);if(x>95)x=95;b[g]=x;int r=100-x;double f2=f+.03*N();if(f2<.4)f2=.4;
   if(U()<.8){int h=(int)lround(r/(5*f2));if(h==g)h--;if(h<1)h=1;if(h>20)h=20;b[h]=r>=5*h?5*h-1:r;}
   else{int r1=(int)(r*(.55+.15*U()));int h=(int)lround(r1/(5*f2)),k=(int)lround((r-r1)/(5*f2));if(h<1)h=1;if(k<1)k=1;if(h==g)h--;if(k==h)k=h>1?h-1:h+1;b[h]=r1>=5*h?5*h-1:r1;b[k]=(r-r1)>=5*k?5*k-1:r-r1;}}
 else if(t==1){ // 3-4 gifts
   double f=.60+lev+.07*N();int tries=0;while(s<92&&tries++<40){int g=5+(int)(U()*14);if(b[g])continue;int x=roundish(5*g*f);if(s+x>100){x=100-s;if(x<5*g*.4)continue;}if(x>=5*g)x=5*g-1;b[g]=x;s+=x;}}
 else if(t==2){ // 4-7 gifts lower fraction
   double f=.42+lev+.07*N();if(f<.2)f=.2;int tries=0;while(s<94&&tries++<60){int g=3+(int)(U()*18);if(b[g])continue;int x=roundish(5*g*f);if(s+x>100){x=100-s;if(x<5*g*.25)continue;}b[g]=x;s+=x;}}
 else if(t==3){ // wide spread
   double r=U();if(r<.3){for(int g=1;g<21;g++)b[g]=(int)lround(g*.476);}
   else if(r<.4){for(int g=1;g<21;g++)b[g]=5;}
   else if(r<.6){int lo=1,hi=13+(int)(U()*4);double q=0;for(int g=lo;g<=hi;g++)q+=g;for(int g=lo;g<=hi;g++)b[g]=(int)lround(100.*g/q);}
   else if(r<.8){int lo=6+(int)(U()*5),hi=lo+7+(int)(U()*4);if(hi>20)hi=20;double q=0;for(int g=lo;g<=hi;g++)q+=g;for(int g=lo;g<=hi;g++)b[g]=(int)lround(100.*g/q);}
   else{for(int g=1;g<21;g++)b[g]=(int)(2+6*exp(-(g-13)*(g-13)/40.)+U());}
   norm(b);}
 else if(t==4){ // low sweep: contiguous low/mid gifts at fraction f
   double f=.5+.8*lev+.1*N();if(f<.25)f=.25;if(f>.85)f=.85;int lo=1+(int)(U()*5);if(U()<.5)lo=2+(int)(U()*3);for(int g=lo;g<21;g++){int x=(int)lround(5*g*f);if(s+x>100){x=100-s;if(x>=5*g*.8*f)b[g]=x;break;}b[g]=x;s+=x;}}
 else if(t==5){ // whales
   int g=U()<.55?20:(U()<.5?19:18);double f=.72+.12*N();if(f>.99)f=.99;if(f<.4)f=.4;int x=(int)(5*g*f);b[g]=x;int r=100-x;if(r>3){int h=1+(int)(U()*8);b[h]=r>=5*h?5*h-1:r;}}
 else if(t==7){addsh(L4[0][(int)(U()*n4[0])],42,b);}
 else if(t==9){double f=.55+lev+.04*N();int tr=0;while(s<86&&tr++<30){int g=9+(int)(U()*8);if(b[g])continue;int x=roundish(5*g*f);if(s+x>100){x=100-s;if(x<5*g*.4)continue;}b[g]=x;s+=x;}int r=100-s;for(int g=6;g>0&&r>0;g--)if(!b[g]&&r>=3.2*g){int x=(int)(3.4*g);b[g]=x;r-=x;}}
 else if(t==8){addsh(L4[1][(int)(U()*n4[1])],42,b);}
 else if(t==10){addsh(L4[2][(int)(U()*n4[2])],42,b);}
 else if(t==11){addsh(L4[3][(int)(U()*n4[3])],42,b);}
 else { // random humans: random gifts random fraction
   int tries=0;double f0=.35+.45*U();while(s<90&&tries++<40){int g=1+(int)(U()*20);if(b[g])continue;int x=(int)(5*g*(f0+.1*N()));if(x<1)x=1;if(x>=5*g)x=5*g-1;if(s+x>100)x=100-s;if(x<1)break;b[g]=x;s+=x;}}
}
static int cmpi(const void*a,const void*b){return *(int*)b-*(int*)a;} static int cmpf(const void*a,const void*b){float d=*(float*)a-*(float*)b;return d<0?-1:d>0;}
static double evalb(int*b,double*mn,int full){ // mean points
 static float o[W];double P=0,M=0;
 for(int w=0;w<W;w++){double v=100;int k=0;static int tg[21];double nt=0;
  for(int g=1;g<21;g++)if(b[g]){if(b[g]>cut[w][g])v+=5*g-b[g];else if(b[g]==cut[w][g]){double p=(double)ncut[w][g]/(ntie[w][g]+1);if(U()<p)v+=5*g-b[g];}}
  M+=v;int lo=0,hi=NP;while(lo<hi){int m=(lo+hi)/2;if(net[w][m]>v+.01)hi=m;else lo=m+1;}double u=(double)(NP-lo)/NP;P+=30+70*(1-u)/(1+2*u);}
 if(mn)*mn=M/W;return P/W;}
int main(int c,char**v){S^=(u64)atoi(v[1])*2654435761ULL;for(int i=0;i<20;i++)U();double l0=atof(v[2]);
 for(int k=0;k<4;k++){char fn[9]="L0.txt";fn[1]='0'+k;FILE*f=fopen(fn,"r");char l[512];while(fgets(l,512,f)){int z=0;char*p=strtok(l," ,\n");while(p){int g,x;if(sscanf(p,"%d:%d",&g,&x)==2){L4[k][n4[k]][z++]=g;L4[k][n4[k]][z++]=x;}p=strtok(0," ,\n");}if(z)n4[k]++;}fclose(f);}
 for(int i=0;i<12;i++)wt[i]=atof(v[3+i]);
 double mc[21]={0},m2[21]={0};
 for(int w=0;w<W;w++){lev=l0+SDL*N();double q[12],t=0;for(int i=0;i<12;i++){q[i]=wt[i]*exp(JIT*N());t+=q[i];}
  for(int i=0;i<NP;i++){double r=U()*t;int k=0;while(k<11&&(r-=q[k])>0)k++;gen(k,B[i]);}
  float n[NP];for(int i=0;i<NP;i++)n[i]=100;
  for(int g=1;g<21;g++){int a[NP];for(int i=0;i<NP;i++)a[i]=B[i][g];qsort(a,NP,4,cmpi);int cu=a[29],ab=0,ti=0;for(int i=0;i<NP;i++){ab+=a[i]>cu;ti+=a[i]==cu;}int left=30-ab;cut[w][g]=cu;ncut[w][g]=left;ntie[w][g]=ti;if(cu==0){left=0;}
   int L=left,T=ti;for(int i=0;i<NP;i++){if(!B[i][g])continue;if(B[i][g]>cu)n[i]+=5*g-B[i][g];else if(B[i][g]==cu&&cu>0){if(U()*T<L){n[i]+=5*g-cu;L--;}T--;}}
   mc[g]+=cu;m2[g]+=cu*(double)cu;}
  memcpy(net[w],n,sizeof n);qsort(net[w],NP,4,cmpf);}
 if(getenv("DUMP")){FILE*f=fopen(getenv("DUMP"),"ab");fwrite(cut,sizeof cut,1,f);fwrite(ncut,sizeof ncut,1,f);fwrite(ntie,sizeof ntie,1,f);fwrite(net,sizeof net,1,f);fclose(f);return 0;}
 printf("cutoffs: ");for(int g=1;g<21;g++)printf("%d:%.0f(%.0f%%,sd%.0f) ",g,mc[g]/W,100*mc[g]/W/(5*g),sqrt(m2[g]/W-mc[g]/W*mc[g]/W));
 double md=0,t9=0;for(int w=0;w<W;w++){md+=net[w][NP/2];t9+=net[w][(int)(NP*.9)];}printf("\nmedian net %.0f top10%% %.0f\n",md/W,t9/W);
 {int q[][2]={{6,16},{4,10},{15,41},{2,4},{8,22},{3,7},{9,26},{19,53},{19,54},{19,56},{19,59},{19,63},{18,54},{17,50},{17,55},{16,48},{20,50},{20,55},{15,36},{15,40},{15,42},{14,40},{13,38},{12,33},{12,36},{11,31},{11,34},{10,29},{9,24},{9,27},{8,22},{8,23},{7,20},{6,17},{5,14},{4,11},{3,8}};for(int i=0;i<37;i++){double p=0;int g=q[i][0],b=q[i][1];for(int w=0;w<W;w++)p+=b>cut[w][g]?1:b==cut[w][g]?(double)ncut[w][g]/(ntie[w][g]+1):0;printf("%d@%d:%.0f%% ",g,b,100*p/W);}puts("");}
 if(c>15){ // evaluate given bid lines from stdin
  int b[21];char line[512];while(fgets(line,512,stdin)){memset(b,0,84);char*p=strtok(line," ,\n");while(p){int g,x;if(sscanf(p,"%d:%d",&g,&x)==2)b[g]=x;p=strtok(0," ,\n");}double m;double pp=evalb(b,&m,1);printf("%.1f net %.0f | ",pp,m);for(int g=1;g<21;g++)if(b[g])printf("%d:%d ",g,b[g]);puts("");}return 0;}
 for(int R=0;R<4;R++){int b[21];gen(R==0?4:R==1?0:R==2?1:2,b);double cur=evalb(b,0,0);double T=1.5;
  for(int it=0;it<16000;it++){int n[21];memcpy(n,b,84);int k=1+(int)(U()*20),h=1+(int)(U()*20);int s=0;for(int g=1;g<21;g++)s+=b[g];double r=U();
   if(r<.6){int d=1+(int)(U()*(U()<.3?20:4));if(d>n[h])d=n[h];n[h]-=d;n[k]+=d;}else if(r<.8){int q=n[k];n[k]=n[h];n[h]=q;}else{int fr=100-s;n[k]+=fr;if(!fr&&n[k])n[k]--;}
   s=0;int bad=0;for(int g=1;g<21;g++){s+=n[g];if(n[g]>=5*g)bad=1;}if(s>100||bad)continue;double e=evalb(n,0,0);T=1.5*(1-it/16000.)+.02;if(e>cur||U()<exp((e-cur)/T*4)){memcpy(b,n,84);cur=e;}}
  double m;cur=evalb(b,&m,0);printf("best %.1f net %.0f : ",cur,m);for(int g=1;g<21;g++)if(b[g])printf("%d:%d ",g,b[g]);puts("");}
}
