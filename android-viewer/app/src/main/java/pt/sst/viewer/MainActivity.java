package pt.sst.viewer;
import android.app.*;import android.os.*;import android.content.*;import android.webkit.*;import android.view.*;import android.widget.*;import java.io.*;
public class MainActivity extends Activity {
 WebView web; File html;
 void immersive(){getWindow().getDecorView().setSystemUiVisibility(5894);}
 public void onCreate(Bundle b){super.onCreate(b);immersive();html=new File(getFilesDir(),"presentation.html");web=new WebView(this);web.setBackgroundColor(0xfff5f2e9);web.getSettings().setJavaScriptEnabled(true);web.getSettings().setDomStorageEnabled(true);web.getSettings().setAllowFileAccess(true);web.getSettings().setUseWideViewPort(true);web.getSettings().setLoadWithOverviewMode(true);web.getSettings().setBuiltInZoomControls(true);web.getSettings().setDisplayZoomControls(false);web.getSettings().setBlockNetworkLoads(true);web.setWebViewClient(new WebViewClient(){public void onPageFinished(WebView v,String u){v.evaluateJavascript("(function(){let m=document.querySelector('meta[name=viewport]');if(!m){m=document.createElement('meta');m.name='viewport';document.head.append(m)}m.content='width=device-width, initial-scale=1';})()",null);}});setContentView(web);if(html.exists())show();else pick();}
 void pick(){Intent i=new Intent(Intent.ACTION_OPEN_DOCUMENT);i.setType("*/*");i.addCategory(Intent.CATEGORY_OPENABLE);startActivityForResult(i,1);}
 void show(){web.loadUrl("file://"+html.getAbsolutePath());immersive();}
 protected void onActivityResult(int r,int c,Intent d){super.onActivityResult(r,c,d);if(r==1&&c==RESULT_OK&&d!=null){try(InputStream in=getContentResolver().openInputStream(d.getData());OutputStream out=new FileOutputStream(html)){byte[] buf=new byte[65536];int n;while((n=in.read(buf))!=-1)out.write(buf,0,n);}catch(Exception e){Toast.makeText(this,e.toString(),Toast.LENGTH_LONG).show();return;}show();}}
 @Override public void onBackPressed(){new AlertDialog.Builder(this).setItems(new String[]{"Abrir outro HTML","Voltar à apresentação","Sair"},(d,i)->{if(i==0)pick();if(i==2)finish();}).show();}
 @Override public void onWindowFocusChanged(boolean f){super.onWindowFocusChanged(f);if(f)immersive();}
}