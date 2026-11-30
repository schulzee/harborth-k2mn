// Simulated annealing in the coset r0 + span(moves) over F_2; minimises the weight.
// usage: anneal model.txt restarts steps seed T0 T1 [target]   prints best weight per restart; writes best vector to stdout at the end
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
static uint64_t s[2];
static inline uint64_t rnd(void){uint64_t s1=s[0],s0=s[1];s[0]=s0;s1^=s1<<23;s[1]=s1^s0^(s1>>17)^(s0>>26);return s[1]+s0;}
static inline double urand(void){return (rnd()>>11)*(1.0/9007199254740992.0);}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r");int P,nm;fscanf(f,"%d %d",&P,&nm);
  char*r0=malloc(P),*y=malloc(P),*best=malloc(P);
  for(int i=0;i<P;i++){int b;fscanf(f,"%d",&b);r0[i]=b;}
  int**fl=malloc(nm*sizeof(int*));int*cnt=malloc(nm*sizeof(int));
  for(int k=0;k<nm;k++){fscanf(f,"%d",&cnt[k]);fl[k]=malloc(cnt[k]*sizeof(int));for(int j=0;j<cnt[k];j++)fscanf(f,"%d",&fl[k][j]);}
  int restarts=atoi(argv[2]);long steps=atol(argv[3]);s[0]=atol(argv[4])*0x9E3779B97F4A7C15ULL+1;s[1]=0xD1B54A32D192ED03ULL^atol(argv[4]);
  double T0=atof(argv[5]),T1=atof(argv[6]);int target=argc>7?atoi(argv[7]):-1;
  for(int i=0;i<100;i++)rnd();
  int H=0;for(int i=0;i<P;i++)H+=r0[i];
  int bo=1<<30;int hist[4096];memset(hist,0,sizeof hist);
  for(int r=0;r<restarts;r++){
    memcpy(y,r0,P);
    for(int t=0;t<5*nm;t++){int k=rnd()%nm;for(int j=0;j<cnt[k];j++)y[fl[k][j]]^=1;}
    int w=0;for(int i=0;i<P;i++)w+=y[i];int bw=w;
    double lr=log(T1/T0);double T=T0;
    for(long st=0;st<steps;st++){
      if((st&1023)==0)T=T0*exp(lr*(double)st/steps);
      int k=rnd()%nm;int d=0;int*q=fl[k];int c=cnt[k];
      for(int j=0;j<c;j++)d+=1-2*y[q[j]];
      if(d<=0||urand()<exp(-d/T)){for(int j=0;j<c;j++)y[q[j]]^=1;w+=d;if(w<bw){bw=w;if(w<bo){bo=w;memcpy(best,y,P);}}}
    }
    if(bw<4096)hist[bw]++;
    if(target>=0&&bw<target){fprintf(stderr,"BELOW TARGET: %d\n",bw);}
  }
  fprintf(stderr,"weight r0=%d best=%d histogram of best per restart:",H,bo);
  for(int i=0;i<4096;i++)if(hist[i])fprintf(stderr," %d:%d",i,hist[i]);fprintf(stderr,"\n");
  for(int i=0;i<P;i++)putchar('0'+best[i]);putchar('\n');
  return 0;}
