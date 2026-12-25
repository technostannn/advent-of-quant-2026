#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
static uint64_t s[2]={0x9E3779B97F4A7C15ULL,0xD1B54A32D192ED03ULL};
static inline uint64_t nx(void){uint64_t a=s[0],b=s[1],r=a+b;b^=a;s[0]=((a<<55)|(a>>9))^b^(b<<14);s[1]=(b<<36)|(b>>28);return r;}
static inline int ri(int n){return (int)(((nx()>>32)*(uint64_t)n)>>32);} // 0..n-1
int main(int argc,char**argv){
  int SIMS=atoi(argv[1]); int N=100;
  float *W=malloc(sizeof(float)*N*N*N);
  for(int a=1;a<=N;a++)for(int b=1;b<=N;b++)for(int c=b;c<=N;c++){
    int arr[3]={a,b,c}; double win=0;
    for(int t=0;t<SIMS;t++){
      int ord[3]={0,1,2}; double key[3];
      for(int i=0;i<3;i++) key[i]=arr[i]+ (nx()>>11)*(1.0/9007199254740992.0)*0.5;
      // sort by key
      for(int i=0;i<3;i++)for(int j=i+1;j<3;j++) if(key[ord[j]]<key[ord[i]]){int x=ord[i];ord[i]=ord[j];ord[j]=x;}
      int held[3]={0,0,0};
      for(int k=0;k<3;k++){
        int p=ord[k]; int M=101-arr[p]; double mean=(M+1)/2.0;
        int best=-1,bv=0,nt=0;
        for(int q=0;q<3;q++){ if(q==p||held[q]==0) continue; int g=held[q];
          if(g<=M && g>mean){ if(g>bv){bv=g;best=q;nt=1;} else if(g==bv){nt++; if(ri(nt)==0)best=q;} } }
        if(best>=0){ held[p]=bv; int Mv=101-arr[best]; held[best]=1+ri(Mv); }
        else held[p]=1+ri(M);
      }
      int mx=held[0]; if(held[1]>mx)mx=held[1]; if(held[2]>mx)mx=held[2];
      int cnt=(held[0]==mx)+(held[1]==mx)+(held[2]==mx);
      if(held[0]==mx) win+=1.0/cnt;
    }
    float v=win/SIMS;
    W[((a-1)*N+(b-1))*N+(c-1)]=v; W[((a-1)*N+(c-1))*N+(b-1)]=v;
  }
  FILE*f=fopen("W.bin","wb"); fwrite(W,sizeof(float),N*N*N,f); fclose(f); return 0;
}
