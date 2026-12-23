// Independent C++17 3D MLS-MPM/APIC numerical prototype.
// This is an experimental weakly-compressible model, not calibrated honey.
#include <algorithm>
#include <array>
#include <cmath>
#include <filesystem>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
namespace fs=std::filesystem;
constexpr int N=40;
constexpr double H=1.0/N, IH=N, DT=.00012, GRAVITY=-9.81, PARTICLE_MASS=1.0, VOLUME=1.0;
constexpr double BULK=18.0, VISCOSITY=1.5;
struct Vec {
 double x=0,y=0,z=0;
 Vec operator+(Vec b)const{return{x+b.x,y+b.y,z+b.z};}
 Vec operator-(Vec b)const{return{x-b.x,y-b.y,z-b.z};}
 Vec operator*(double k)const{return{x*k,y*k,z*k};}
 Vec operator/(double k)const{return{x/k,y/k,z/k};}
 Vec&operator+=(Vec b){x+=b.x;y+=b.y;z+=b.z;return *this;}
};
struct Mat {
 std::array<double,9> a{};
 double&operator()(int i,int j){return a[i*3+j];}
 double operator()(int i,int j)const{return a[i*3+j];}
 Mat operator+(const Mat&b)const{Mat r;for(int k=0;k<9;k++)r.a[k]=a[k]+b.a[k];return r;}
 Mat operator*(double v)const{Mat r;for(int k=0;k<9;k++)r.a[k]=a[k]*v;return r;}
 Vec operator*(Vec v)const{return{a[0]*v.x+a[1]*v.y+a[2]*v.z,a[3]*v.x+a[4]*v.y+a[5]*v.z,a[6]*v.x+a[7]*v.y+a[8]*v.z};}
};
Mat outer(Vec a,Vec b){Mat m;double p[3]={a.x,a.y,a.z},q[3]={b.x,b.y,b.z};for(int i=0;i<3;i++)for(int j=0;j<3;j++)m(i,j)=p[i]*q[j];return m;}
struct P{Vec x,v;Mat C;double J=1;};
struct G{Vec mv;double mass=0;};
std::vector<G> grid(N*N*N);
std::vector<P> particles;
int grid_collision_events=0,particle_clamp_events=0;
size_t idx(int i,int j,int k){return size_t((k*N+j)*N+i);}
// Simple analytic domed pancake obstacle with plate outside radius.
double cake(double x,double z){double r=std::hypot(x-.5,z-.5);return r<.27?.35+.018*std::pow(std::max(0.,1.-r*r/(.27*.27)),2.):.10;}
std::array<double,3> weights(double x){return{.5*(1.5-x)*(1.5-x),.75-(x-1)*(x-1),.5*(x-.5)*(x-.5)};}
void initialize(){for(int iz=0;iz<12;iz++)for(int iy=0;iy<12;iy++)for(int ix=0;ix<12;ix++){P p;p.x={.46+(ix-5.5)*.0042,.76+(iy-5.5)*.0042,.46+(iz-5.5)*.0042};p.v={.02,0,0};particles.push_back(p);}}
void step(){
 std::fill(grid.begin(),grid.end(),G{});
 for(auto&p:particles){
  int bx=int(std::floor(p.x.x*IH-.5)),by=int(std::floor(p.x.y*IH-.5)),bz=int(std::floor(p.x.z*IH-.5));
  Vec fx={p.x.x*IH-bx,p.x.y*IH-by,p.x.z*IH-bz};
  auto wx=weights(fx.x),wy=weights(fx.y),wz=weights(fx.z);
  double pressure=BULK*(std::pow(std::clamp(p.J,.6,1.8),-2.)-1.);
  Mat stress;
  for(int i=0;i<3;i++)for(int j=0;j<3;j++)stress(i,j)=VISCOSITY*(p.C(i,j)+p.C(j,i))-(i==j?pressure:0);
  Mat affine=p.C*PARTICLE_MASS+stress*(-DT*4*IH*IH*VOLUME);
  for(int k=0;k<3;k++)for(int j=0;j<3;j++)for(int i=0;i<3;i++){
   int x=bx+i,y=by+j,z=bz+k;if(x<0||y<0||z<0||x>=N||y>=N||z>=N)continue;
   double w=wx[i]*wy[j]*wz[k];Vec d={(i-fx.x)*H,(j-fx.y)*H,(k-fx.z)*H};
   G&g=grid[idx(x,y,z)];g.mass+=w*PARTICLE_MASS;g.mv+=(p.v*PARTICLE_MASS+affine*d)*w;
  }
 }
 for(int z=0;z<N;z++)for(int y=0;y<N;y++)for(int x=0;x<N;x++){
  G&g=grid[idx(x,y,z)];if(g.mass<1e-10)continue;
  g.mv=g.mv/g.mass;g.mv.y+=DT*GRAVITY;
  double cx=x*H,cy=y*H,cz=z*H;
  if(cy<=cake(cx,cz)+.028 && g.mv.y<0){g.mv.y=0;grid_collision_events++;}
  if((x<3&&g.mv.x<0)||(x>=N-3&&g.mv.x>0))g.mv.x=0;
  if((z<3&&g.mv.z<0)||(z>=N-3&&g.mv.z>0))g.mv.z=0;
  if(y>=N-3&&g.mv.y>0)g.mv.y=0;
 }
 for(auto&p:particles){
  int bx=int(std::floor(p.x.x*IH-.5)),by=int(std::floor(p.x.y*IH-.5)),bz=int(std::floor(p.x.z*IH-.5));
  Vec fx={p.x.x*IH-bx,p.x.y*IH-by,p.x.z*IH-bz};
  auto wx=weights(fx.x),wy=weights(fx.y),wz=weights(fx.z);p.v={};p.C={};
  for(int k=0;k<3;k++)for(int j=0;j<3;j++)for(int i=0;i<3;i++){
   int x=bx+i,y=by+j,z=bz+k;if(x<0||y<0||z<0||x>=N||y>=N||z>=N)continue;
   double w=wx[i]*wy[j]*wz[k];Vec d={(i-fx.x)*H,(j-fx.y)*H,(k-fx.z)*H};
   Vec gv=grid[idx(x,y,z)].mv;p.v+=gv*w;p.C=p.C+outer(gv,d)*(4*IH*w);
  }
  p.J=std::clamp(p.J*(1+DT*(p.C(0,0)+p.C(1,1)+p.C(2,2))),.6,1.8);
  p.x+=p.v*DT;p.x.x=std::clamp(p.x.x,.05,.95);p.x.z=std::clamp(p.x.z,.05,.95);
  if(p.x.y<=cake(p.x.x,p.x.z)+.008)particle_clamp_events++;
  p.x.y=std::clamp(p.x.y,cake(p.x.x,p.x.z)+.008,.94);
  if(p.x.y<=cake(p.x.x,p.x.z)+.0081&&p.v.y<0)p.v.y=0;
  for(double v:{p.x.x,p.x.y,p.x.z,p.v.x,p.v.y,p.v.z,p.J})
   if(!std::isfinite(v))throw std::runtime_error("Nonfinite particle");
  if(std::hypot(p.v.x,std::hypot(p.v.y,p.v.z))>100)throw std::runtime_error("Excess velocity");
 }
}
void save(const fs::path& out,int n){
 std::ofstream csv(out/("frame_"+std::to_string(n)+".csv"));csv<<"x,y,z\n";
 std::ofstream obj(out/("frame_"+std::to_string(n)+".obj"));obj<<std::fixed<<std::setprecision(7);
 csv<<std::fixed<<std::setprecision(7);
 for(const auto&p:particles){
  csv<<p.x.x<<","<<p.x.y<<","<<p.x.z<<"\n";
  obj<<"v "<<p.x.x<<" "<<p.x.y<<" "<<p.x.z<<"\n";
 }
}
int main(int argc,char**argv){
 try{
  fs::path out=argc>1?argv[1]:"output3d";fs::create_directories(out);initialize();
  double y0=0;for(auto&p:particles)y0+=p.x.y;y0/=particles.size();
  constexpr int STEPS=3600;
  for(int t=0;t<=STEPS;t++){if(t%900==0){save(out,t/900);std::cout<<"frame "<<t/900<<"\n";}if(t<STEPS)step();}
  double y1=0,minclear=1e9,maxspeed=0;
  for(auto&p:particles){
   y1+=p.x.y;minclear=std::min(minclear,p.x.y-cake(p.x.x,p.x.z));
   maxspeed=std::max(maxspeed,std::hypot(p.v.x,std::hypot(p.v.y,p.v.z)));
  }
  y1/=particles.size();
  if(particles.size()!=1728||!(y1<y0-.01)||minclear<.007||maxspeed>100||grid_collision_events<1)throw std::runtime_error("Regression failure");
  std::ofstream stats(out/"stats.json");
  stats<<std::setprecision(10)
    <<"{\"dimension\":3,\"particles\":"<<particles.size()
    <<",\"steps\":"<<STEPS<<",\"frames\":5,\"center_of_mass_y_initial\":"<<y0
    <<",\"center_of_mass_y_final\":"<<y1<<",\"min_collision_clearance\":"<<minclear
    <<",\"max_velocity\":"<<maxspeed<<",\"grid_collision_events\":"<<grid_collision_events
    <<",\"particle_clamp_events\":"<<particle_clamp_events<<",\"passed\":true}\n";
  std::cout<<"PASS 3D: y "<<y0<<" -> "<<y1<<" clearance "<<minclear<<"\n";
 }catch(const std::exception&e){std::cerr<<"FAILED "<<e.what()<<"\n";return 1;}
 return 0;
}
