#include <stdio.h>
#include <string.h>
#include <stdlib.h>
static char P[6561][9];int n;
void g(int t,int b,int d,char*c){if(t==8){memcpy(P[n],c,8);P[n++][8]=0;return;}
 c[t]='M';g(t+1,b+1,d,c); if(b){c[t]='T';g(t+1,b-1,d,c);} if(d<3){c[t]='D';g(t+1,b,d+1,c);}}
int main(){char c[9]={0};g(0,0,0,c);signed char*M=malloc((long)n*n);
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){int r=0;for(int t=0;t<8&&!r;t++){if(P[i][t]=='T'&&P[j][t]=='M')r=1;else if(P[i][t]=='M'&&P[j][t]=='T')r=-1;}M[(long)i*n+j]=r;}
 FILE*f=fopen("M.bin","wb");fwrite(M,1,(long)n*n,f);fclose(f);f=fopen("P.txt","w");for(int i=0;i<n;i++)fprintf(f,"%s\n",P[i]);fclose(f);printf("%d plans\n",n);}
