// Source-linked, bounded inference specimen; upstream pinned llama.cpp public API.
// One input over stdin, output only visible answer; no tool access.
#include "llama.h"
#include <iostream>
#include <string>
#include <vector>
#include <chrono>
#include <cstdlib>
#include <memory>
#include <cstring>
int main(int argc, char **argv) {
 if(argc!=4){std::cerr<<"usage: edge-runner model.gguf none|low|medium max_tokens\n";return 2;}
 std::string effort=argv[2], user;
 if(effort!="none"&&effort!="low"&&effort!="medium")return 2;
 char* end=nullptr; long max=std::strtol(argv[3],&end,10);
 if(!end||*end||max<1||max>512)return 2;
 for(char ch; std::cin.get(ch);){if(user.size()>=1600)return 2;user+=ch;}
 if(user.empty()||user.find("<|")!=std::string::npos||user.find("<think>")!=std::string::npos||user.find("</think>")!=std::string::npos)return 2;
 llama_log_set([](ggml_log_level l,const char* s,void*){if(l>=GGML_LOG_LEVEL_ERROR)std::cerr<<s;},nullptr);
 auto started=std::chrono::steady_clock::now();
 llama_backend_init();
 auto mp=llama_model_default_params();mp.n_gpu_layers=0;
 using Model=std::unique_ptr<llama_model,decltype(&llama_model_free)>;
 Model m(llama_model_load_from_file(argv[1],mp),llama_model_free);
 if(!m)return 3;
 auto cp=llama_context_default_params();cp.n_ctx=2048;cp.n_batch=2048;cp.n_threads=4;cp.n_threads_batch=4;
 using Ctx=std::unique_ptr<llama_context,decltype(&llama_free)>;
 Ctx ctx(llama_init_from_model(m.get(),cp),llama_free);if(!ctx)return 3;
 const llama_vocab*v=llama_model_get_vocab(m.get());
 // Exact pinned GGUF template for a single system and user turn.
 std::string prompt="<|system|>Reasoning effort: "+effort+"<|end|><|user|>"+user+"<|end|><|assistant|>";
 int n=-llama_tokenize(v,prompt.data(),prompt.size(),nullptr,0,true,true);
 if(n<=0||n+max>=2048)return 2;
 std::vector<llama_token> toks(n);
 if(llama_tokenize(v,prompt.data(),prompt.size(),toks.data(),n,true,true)!=n)return 3;
 using Batch=std::unique_ptr<llama_batch_ext,decltype(&llama_batch_ext_free)>;
 Batch batch(llama_batch_ext_init(ctx.get()),llama_batch_ext_free); if(!batch)return 3;
 auto decode=[&](const llama_token* t,int len,llama_pos start){
  llama_batch_ext_clear(batch.get());
  for(int i=0;i<len;i++){int k=llama_batch_ext_add_token(batch.get(),0,t[i]);if(k<0)return false;llama_pos pos=start+i;llama_batch_ext_set_pos(batch.get(),k,&pos);}
  llama_batch_ext_set_output_logits(batch.get(),len-1,true);
  return llama_process(ctx.get(),LLAMA_PROCESS_TYPE_DECODE,batch.get())==0;
 };
 if(!decode(toks.data(),n,0))return 3;
 using Sampler=std::unique_ptr<llama_sampler,decltype(&llama_sampler_free)>;
 Sampler smpl(llama_sampler_init_greedy(),llama_sampler_free);
 std::string answer; int count=0;bool ended=false;
 auto prefilled=std::chrono::steady_clock::now();
 for(;count<max;count++){
  llama_token t=llama_sampler_sample(smpl.get(),ctx.get(),-1);
  if(llama_vocab_is_eog(v,t)){ended=true;break;}
  char buf[1024];int len=llama_token_to_piece(v,t,buf,sizeof(buf),0,true);
  if(len<0)return 3;
  answer.append(buf,len);
  if(count+1<max&&!decode(&t,1,n+count))return 3;
 }
 auto done=std::chrono::steady_clock::now();
 if(auto i=answer.rfind("</think>");i!=std::string::npos)answer=answer.substr(i+8);
 else if(answer.find("<think>")!=std::string::npos)answer.clear();
 std::cout<<answer<<"\n";
 std::cerr<<"METRICS prompt_tokens="<<n<<" generated_tokens="<<count<<" init_prefill_ms="<<std::chrono::duration_cast<std::chrono::milliseconds>(prefilled-started).count()<<" decode_ms="<<std::chrono::duration_cast<std::chrono::milliseconds>(done-prefilled).count()<<" stopped="<<(ended?"eog":"limit")<<"\n";
 return answer.empty()?4:0;
}
