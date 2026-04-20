import sys
from src.pipeline.factory import PipelineFactory
from src.storage.prompt_store import save_discussion
from config.settings import config

class GDPRCLI:
    def __init__(self):
        self.factory = PipelineFactory(config.models.embedding_model)
        self.pipeline = None
    
    def run(self):
        print("\n GDPR RAG System - Ready")
        print("Commands:")
        print("  /rebuild - Rebuild the index")
        print("  /exit    - Exit the program")
        print()
        
        try:
            self.pipeline = self.factory.create_pipeline()
        except Exception as e:
            print(f"Failed to initialize pipeline: {e}")
            import traceback
            traceback.print_exc()
            return
        
        while True:
            try:
                query = input("\nAsk a question: ").strip()
                
                if not query:
                    continue
                
                if query == "/exit":
                    break
                elif query == "/rebuild":
                    self.pipeline = self.factory.create_pipeline(force_rebuild=True)
                    print("Pipeline rebuilt successfully")
                else:
                    result = self.pipeline.answer(query)
                    print(f"\nAnswer:\n{result.answer}")
                    save_discussion(result, config.paths.discussions_dir)
                    
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except Exception as e:
                print(f"Error: {e}")
                import traceback
                traceback.print_exc()