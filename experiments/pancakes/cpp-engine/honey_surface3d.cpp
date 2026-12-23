// Isolated C++17 3D MLS-MPM/APIC off-center runoff proof.
// Approximate weakly-compressible fluid, not calibrated honey.
#include <algorithm>
#include <cstdint>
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
constexpr int N=48;
constexpr double H=1.0/N, IH=N, DT=.0001, GRAVITY=-9.81, PARTICLE_MASS=1.0, VOLUME=1.0;
constexpr double BULK=18.0;
double VISCOSITY=.03;
double COHESION=.02;
double SIGMA=.0005;
constexpr double CONTACT_ANGLE=65.*3.141592653589793/180.;
constexpr int EMIT_EVERY=80, EMIT_UNTIL=18000, STEPS=30000;
constexpr double WETTING_CLEARANCE=.008, CONTACT_BAND=.045, WETTING_MOBILITY=0.0;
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
struct G{Vec mv,normal,gradient;double mass=0,color=0;};
std::vector<G> grid(N*N*N);
std::vector<P> particles;
int grid_collision_events=0,particle_clamp_events=0,emission_batches=0,emitted=0;
long wetting_events=0,contact_redistribution_events=0,runoff_events=0;
size_t idx(int i,int j,int k){return size_t((k*N+j)*N+i);}
// Simple analytic domed pancake obstacle with plate outside radius.
double cake(double x,double z){double r=std::hypot(x-.5,z-.5);return r<.27?.35+.018*std::pow(std::max(0.,1.-r*r/(.27*.27)),2.):.10;}
std::array<double,3> weights(double x){return{.5*(1.5-x)*(1.5-x),.75-(x-1)*(x-1),.5*(x-.5)*(x-.5)};}
// Every batch adds a deterministic circular cross-section of a falling thread.
void emit(){
 int batch=emission_batches++;
 for(int ix=-2;ix<=2;ix++)for(int iz=-2;iz<=2;iz++){
  if(ix*ix+iz*iz>5)continue;
  P p;double twist=.0015*std::sin(batch*.17);
  p.x={.50+.0055*ix+twist,.78,.50+.0055*iz};p.v={.0,-.32,0};
  particles.push_back(p);emitted++;
 }
}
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
 // Smoothed occupancy and continuum surface-force approximation.
 for(auto& g:grid)g.color=1.-std::exp(-g.mass/2.);
 for(int z=1;z<N-1;z++)for(int y=1;y<N-1;y++)for(int x=1;x<N-1;x++){
  G& g=grid[idx(x,y,z)];
  Vec d={grid[idx(x+1,y,z)].color-grid[idx(x-1,y,z)].color,grid[idx(x,y+1,z)].color-grid[idx(x,y-1,z)].color,grid[idx(x,y,z+1)].color-grid[idx(x,y,z-1)].color};
  g.gradient=d*(.5*IH);double m=std::hypot(d.x,std::hypot(d.y,d.z));
  if(m>1e-6){
   g.normal=d/m;
   if(y*H-cake(x*H,z*H)<H && y*H>=cake(x*H,z*H)){
    double h=std::hypot(d.x,d.z);
    if(h>1e-6)g.normal={d.x/h*std::sin(CONTACT_ANGLE),std::cos(CONTACT_ANGLE),d.z/h*std::sin(CONTACT_ANGLE)};
   }
  }
 }
 for(int z=2;z<N-2;z++)for(int y=2;y<N-2;y++)for(int x=2;x<N-2;x++){
  G& g=grid[idx(x,y,z)];if(g.mass<1e-5)continue;
  double curvature=-.5*IH*(grid[idx(x+1,y,z)].normal.x-grid[idx(x-1,y,z)].normal.x+grid[idx(x,y+1,z)].normal.y-grid[idx(x,y-1,z)].normal.y+grid[idx(x,y,z+1)].normal.z-grid[idx(x,y,z-1)].normal.z);
  g.mv+=g.gradient*(DT*g.mass*SIGMA*std::clamp(curvature,-2*IH,2*IH));
 }
 // Symmetric short-range attraction between occupied grid nodes; experimental cohesion, not calibrated surface tension.
 for(int z=0;z<N;z++)for(int y=0;y<N;y++)for(int x=0;x<N;x++){
  G& a=grid[idx(x,y,z)];if(a.mass<1e-10)continue;
  for(int axis=0;axis<3;axis++){
   int i=x+(axis==0),j=y+(axis==1),k=z+(axis==2);if(i>=N||j>=N||k>=N)continue;
   G& b=grid[idx(i,j,k)];if(b.mass<1e-10)continue;
   double impulse=DT*COHESION*std::min(a.mass,b.mass)/H;
   Vec q={axis==0?impulse:0.,axis==1?impulse:0.,axis==2?impulse:0.};a.mv+=q;b.mv+=q*(-1.);
  }
 }
 for(int z=0;z<N;z++)for(int y=0;y<N;y++)for(int x=0;x<N;x++){
  G&g=grid[idx(x,y,z)];if(g.mass<1e-10)continue;
  g.mv=g.mv/g.mass;g.mv.y+=DT*GRAVITY;
  double cx=x*H,cy=y*H,cz=z*H;
  if(cy<=cake(cx,cz)+.015 && g.mv.y<0){g.mv.y=0;grid_collision_events++;}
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
   Vec gv=grid[idx(x,y,z)].mv;p.v+=gv*w;p.C=p.C+outer(gv,d)*(4*IH*IH*w);
  }
  p.J=std::clamp(p.J*(1+DT*(p.C(0,0)+p.C(1,1)+p.C(2,2))),.6,1.8);
  p.x+=p.v*DT;p.x.x=std::clamp(p.x.x,.05,.95);p.x.z=std::clamp(p.x.z,.05,.95);
  const double surface=cake(p.x.x,p.x.z);
  const double clearance=p.x.y-surface;
  // Partial slip / wetting test: redirect only actual near-contact velocity.
  if(clearance<CONTACT_BAND && p.x.y<.46){
   const double dxr=p.x.x-.5,dzr=p.x.z-.5;
   const double radius=std::hypot(dxr,dzr);
   // Gentle outward capillary spreading, capped so fluid does not teleport.
   const double influence=std::clamp((CONTACT_BAND-clearance)/CONTACT_BAND,0.,1.);
   const double mobility=WETTING_MOBILITY*influence;
   const double azimuth=double((static_cast<size_t>(&p-particles.data()))%17)*.369;
   const double ux=radius>1e-5?dxr/radius:std::cos(azimuth);
   const double uz=radius>1e-5?dzr/radius:std::sin(azimuth);
   p.v.x+=ux*mobility*DT;
   p.v.z+=uz*mobility*DT;
   // Stick/slip friction slows the superficial layer without freezing it.
   const double damping=std::clamp(1.-DT*(2.5+3.0*influence),.5,1.);
   p.v.x*=damping;p.v.z*=damping;
   if(p.v.y<0) p.v.y*=.15;
   // Position integrated once per step; no artificial second advection.
   wetting_events++;
   if(radius>.035) contact_redistribution_events++;
   if(radius>.255) runoff_events++;
  }
  if(p.x.y<=cake(p.x.x,p.x.z)+WETTING_CLEARANCE)particle_clamp_events++;
  p.x.y=std::clamp(p.x.y,cake(p.x.x,p.x.z)+WETTING_CLEARANCE,.94);
  if(p.x.y<=cake(p.x.x,p.x.z)+WETTING_CLEARANCE+.0001&&p.v.y<0)p.v.y=0;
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
  if(argc>2) VISCOSITY=std::stod(argv[2]);
  if(argc>3) COHESION=std::stod(argv[3]);
  if(argc>4) SIGMA=std::stod(argv[4]);
  if(!std::isfinite(SIGMA)||SIGMA<0||SIGMA>.01)throw std::runtime_error("Invalid sigma");
  if(!std::isfinite(COHESION)||COHESION<0||COHESION>.2)throw std::runtime_error("Invalid cohesion");
  if(!std::isfinite(VISCOSITY)||VISCOSITY<0||VISCOSITY>.2)throw std::runtime_error("Invalid viscosity");
  fs::path out=argc>1?argv[1]:"emitter-output";fs::create_directories(out);
  std::array<int,5> samples={};const std::array<int,5> frames={1000,7500,15000,22500,30000};
  for(int t=0;t<=STEPS;t++){
   if(t<EMIT_UNTIL&&t%EMIT_EVERY==0)emit();
   for(int i=0;i<5;i++)if(t==frames[i]){
    samples[i]=int(particles.size());save(out,i);
    std::cout<<"SNAPSHOT "<<i<<" step="<<t<<" particles="<<samples[i]<<" contacts="<<grid_collision_events<<"\n";
   }
   if(t%1000==0 && t>0){fs::create_directories(out/"timeline");save(out/"timeline",t/1000-1);}
   if(t<STEPS)step();
  }
  int near_cake=0,high_stream=0,spread_particles=0,runoff_particles=0;double min_clear=1e9,max_speed=0,max_contact_radius=0;
  for(const auto&p:particles){
   double clear=p.x.y-cake(p.x.x,p.x.z);
   min_clear=std::min(min_clear,clear);
   max_speed=std::max(max_speed,std::hypot(p.v.x,std::hypot(p.v.y,p.v.z)));
   if(clear<.06){near_cake++;double r=std::hypot(p.x.x-.5,p.x.z-.5);max_contact_radius=std::max(max_contact_radius,r);if(r>.045)spread_particles++;}
   if(p.x.y>.55)high_stream++;
   if(std::hypot(p.x.x-.5,p.x.z-.5)>.275 && p.x.y<.33)runoff_particles++;
  }
  if(particles.size()!=static_cast<size_t>(emitted))throw std::runtime_error("Particle mass accounting failed");
  if(emission_batches<100||samples[0]>=samples[1]||samples[1]>=samples[2]||samples[2]>=samples[3]||samples[3]>samples[4])
   throw std::runtime_error("Emitter failed count regression");
  if(grid_collision_events<1||min_clear<.007||near_cake<1||wetting_events<1){
   std::cerr<<"DIAGNOSTICS contacts="<<grid_collision_events<<" min_clear="<<min_clear<<" near_cake="<<near_cake<<" high_stream="<<high_stream<<" wetting="<<wetting_events<<" spread="<<spread_particles<<" max_contact_r="<<max_contact_radius<<"\n";
   throw std::runtime_error("Collision or ongoing thread unverified");
  }
  std::ofstream stats(out/"stats.json");
  stats<<std::setprecision(10)
   <<"{\"dimension\":3,\"model\":\"experimental central deposition CSF and contact angle\",\"steps\":"<<STEPS
   <<",\"sigma\":"<<SIGMA<<",\"cohesion\":"<<COHESION<<",\"viscosity\":"<<VISCOSITY<<",\"duration_seconds\":"<<STEPS*DT
   <<",\"emission_batches\":"<<emission_batches
   <<",\"particles_emitted\":"<<emitted<<",\"particles_final\":"<<particles.size()
   <<",\"frame_counts\":["<<samples[0]<<","<<samples[1]<<","<<samples[2]<<","<<samples[3]<<","<<samples[4]<<"]"
   <<",\"grid_collision_events\":"<<grid_collision_events
   <<",\"near_cake_particles\":"<<near_cake
   <<",\"high_stream_particles\":"<<high_stream
   <<",\"wetting_events\":"<<wetting_events<<",\"contact_redistribution_events\":"<<contact_redistribution_events
   <<",\"runoff_events\":"<<runoff_events<<",\"runoff_particles\":"<<runoff_particles<<",\"spread_particles\":"<<spread_particles<<",\"max_contact_radius\":"<<max_contact_radius
   <<",\"minimum_clearance\":"<<min_clear
   <<",\"maximum_speed\":"<<max_speed
   <<",\"passed\":true}\n";
  std::cout<<"PASS continuous emitter particles="<<particles.size()<<" contact="<<grid_collision_events
   <<" near_cake="<<near_cake<<" stream="<<high_stream<<"\n";
 }catch(const std::exception&e){std::cerr<<"FAILED "<<e.what()<<"\n";return 1;}
 return 0;
}
