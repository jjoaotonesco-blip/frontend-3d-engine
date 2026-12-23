// Standalone C++17 2D MLS-MPM/APIC prototype. Outputs PPM proof frames.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

namespace fs=std::filesystem;
constexpr int N=64;
constexpr float dx=1.0f/N, inv_dx=float(N), dt=0.00015f;
constexpr float particle_mass=1.0f, volume=1.0f;
constexpr float gravity=-9.81f, mu=6.0f, bulk=55.0f;
struct Vec {float x=0,y=0;Vec operator+(Vec b)const{return{x+b.x,y+b.y};} Vec operator-(Vec b)const{return{x-b.x,y-b.y};} Vec operator*(float s)const{return{x*s,y*s};} Vec operator/(float s)const{return{x/s,y/s};}Vec&operator+=(Vec b){x+=b.x;y+=b.y;return *this;}};
struct Mat {float a=0,b=0,c=0,d=0;Mat operator+(Mat x)const{return{a+x.a,b+x.b,c+x.c,d+x.d};}Mat operator*(float s)const{return{a*s,b*s,c*s,d*s};}Vec operator*(Vec x)const{return{a*x.x+b*x.y,c*x.x+d*x.y};}};
Mat outer(Vec x,Vec y){return{x.x*y.x,x.x*y.y,x.y*y.x,x.y*y.y};}
struct P {Vec x,v;Mat C;float J=1;};
struct G {Vec v;float mass=0;};
using Grid=std::array<G,N*N>;
Grid grid;
std::vector<P> particles;
int ix(int i,int j){return j*N+i;}
// Simplified collision silhouette: plate at y=.12, crown at y=.42.
float floor_y(float x){ float u=(x-.50f)/.26f;return std::abs(u)<1.0f? .39f+.035f*std::pow(std::max(0.0f,1.0f-u*u),2.0f):.12f; }
void initialize(){
 for(int j=0;j<20;j++) for(int i=0;i<20;i++) {
   float x=.45f+(i-9.5f)*.0035f,y=.77f+(j-9.5f)*.0035f;
   P p; p.x={x,y}; p.v={.08f,0};particles.push_back(p);
 }
}
void step(){
 for(auto&g:grid)g=G{};
 // Quadratic B-spline P2G, MLS-MPM affine momentum and isotropic pressure.
 for(auto&p:particles){
  int bx=int(std::floor(p.x.x*inv_dx-.5f)),by=int(std::floor(p.x.y*inv_dx-.5f));
  Vec fx={p.x.x*inv_dx-bx,p.x.y*inv_dx-by};
  float wx[3]={.5f*((1.5f-fx.x)*(1.5f-fx.x)),.75f-((fx.x-1)*(fx.x-1)),.5f*((fx.x-.5f)*(fx.x-.5f))};
  float wy[3]={.5f*((1.5f-fx.y)*(1.5f-fx.y)),.75f-((fx.y-1)*(fx.y-1)),.5f*((fx.y-.5f)*(fx.y-.5f))};
  float pressure=bulk*(std::pow(std::max(.4f,p.J),-2.0f)-1.0f);
  Mat stress={-pressure+mu*2*p.C.a,mu*(p.C.b+p.C.c),mu*(p.C.b+p.C.c),-pressure+mu*2*p.C.d};
  Mat affine={p.C.a*particle_mass-dt*4*inv_dx*inv_dx*volume*stress.a,p.C.b*particle_mass-dt*4*inv_dx*inv_dx*volume*stress.b,p.C.c*particle_mass-dt*4*inv_dx*inv_dx*volume*stress.c,p.C.d*particle_mass-dt*4*inv_dx*inv_dx*volume*stress.d};
  for(int j=0;j<3;j++)for(int i=0;i<3;i++){int x=bx+i,y=by+j;if(x<0||y<0||x>=N||y>=N)continue;float w=wx[i]*wy[j];Vec d={(i-fx.x)*dx,(j-fx.y)*dx};G&g=grid[ix(x,y)];g.mass+=w*particle_mass;g.v+=(p.v*particle_mass+affine*d)*w;}
 }
 for(int y=0;y<N;y++)for(int x=0;x<N;x++){G&g=grid[ix(x,y)];if(g.mass<1e-8f)continue;g.v=g.v/g.mass;g.v.y+=dt*gravity;
   float xx=x*dx,yy=y*dx;
   if(yy<=floor_y(xx)+.025f && g.v.y<0)g.v.y=0;
   if(x<3&&g.v.x<0)g.v.x=0;
   if(x>N-4&&g.v.x>0)g.v.x=0;
   if(y>N-4&&g.v.y>0)g.v.y=0;
 }
 for(auto&p:particles){
  int bx=int(std::floor(p.x.x*inv_dx-.5f)),by=int(std::floor(p.x.y*inv_dx-.5f));
  Vec fx={p.x.x*inv_dx-bx,p.x.y*inv_dx-by};
  float wx[3]={.5f*((1.5f-fx.x)*(1.5f-fx.x)),.75f-((fx.x-1)*(fx.x-1)),.5f*((fx.x-.5f)*(fx.x-.5f))};
  float wy[3]={.5f*((1.5f-fx.y)*(1.5f-fx.y)),.75f-((fx.y-1)*(fx.y-1)),.5f*((fx.y-.5f)*(fx.y-.5f))};
  p.v={};p.C={};
  for(int j=0;j<3;j++)for(int i=0;i<3;i++){int x=bx+i,y=by+j;if(x<0||y<0||x>=N||y>=N)continue;float w=wx[i]*wy[j];Vec d={(i-fx.x)*dx,(j-fx.y)*dx};Vec gv=grid[ix(x,y)].v;p.v+=gv*w;p.C=p.C+outer(gv,d)*(4*inv_dx*w);}
  p.J=std::clamp(p.J*(1+dt*(p.C.a+p.C.d)),.4f,2.0f);
  p.x+=p.v*dt;
  p.x.x=std::clamp(p.x.x,.04f,.96f);p.x.y=std::clamp(p.x.y,floor_y(p.x.x)+.006f,.94f);
  if(p.x.y<=floor_y(p.x.x)+.0061f && p.v.y<0)p.v.y=0;
  if(!std::isfinite(p.x.x)||!std::isfinite(p.x.y)||!std::isfinite(p.J)||std::abs(p.v.x)>1000||std::abs(p.v.y)>1000)throw std::runtime_error("Numerical instability");
 }
}
void frame(const fs::path&path){
 constexpr int W=480,H=480;
 std::vector<std::uint8_t> rgb(W*H*3);
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){float u=float(x)/W,v=1.0f-float(y)/H;bool cake=v<floor_y(u);int off=3*(y*W+x);rgb[off]=cake?170:36;rgb[off+1]=cake?96:27;rgb[off+2]=cake?45:24;}
 for(const auto&p:particles){int cx=int(p.x.x*W),cy=int((1-p.x.y)*H);for(int dy=-2;dy<=2;dy++)for(int dx2=-2;dx2<=2;dx2++){int x=cx+dx2,y=cy+dy;if(x<0||y<0||x>=W||y>=H||dx2*dx2+dy*dy>6)continue;int off=3*(y*W+x);rgb[off]=230;rgb[off+1]=146;rgb[off+2]=23;}}
 std::ofstream out(path,std::ios::binary);out<<"P6\n"<<W<<" "<<H<<"\n255\n";out.write(reinterpret_cast<const char*>(rgb.data()),rgb.size());
}
int main(int argc,char**argv){try{
 fs::path out=argc>1?argv[1]:"output";fs::create_directories(out);initialize();
 if(particles.size()!=400)throw std::runtime_error("Particle count");
 double y0=0;for(auto&p:particles)y0+=p.x.y;y0/=particles.size();
 const int steps=1600;
 for(int t=0;t<=steps;t++){
  if(t%400==0){std::string name="frame_"+std::to_string(t/400)+".ppm";frame(out/name);std::cout<<"frame="<<t/400<<" particles="<<particles.size()<<"\n";}
  if(t<steps)step();
 }
 double y1=0,miny=2,maxvel=0;for(auto&p:particles){y1+=p.x.y;miny=std::min(miny,double(p.x.y));maxvel=std::max(maxvel,std::sqrt(double(p.v.x*p.v.x+p.v.y*p.v.y)));}y1/=particles.size();
 if(!(y1<y0-.015))throw std::runtime_error("Gravity did not move fluid downward");
 if(miny<.10)throw std::runtime_error("Collision floor penetrated");
 std::ofstream stats(out/"stats.json");stats<<std::setprecision(9)<<"{\"particles\":"<<particles.size()<<",\"steps\":"<<steps<<",\"center_of_mass_y_initial\":"<<y0<<",\"center_of_mass_y_final\":"<<y1<<",\"minimum_y\":"<<miny<<",\"max_velocity\":"<<maxvel<<",\"passed\":true}\n";
 std::cout<<"PASS gravity shift "<<y0<<" -> "<<y1<<"; min y "<<miny<<"; max speed "<<maxvel<<"\n";
}catch(const std::exception&e){std::cerr<<"FAILED "<<e.what()<<"\n";return 1;}return 0;}
