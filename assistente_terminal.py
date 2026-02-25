import sys
from knowledge_base import KnowledgeBase

def main():
    kb = KnowledgeBase()
    
    print("=" * 60)
    print("🤖 ASSISTENTE VIRTUAL - ESTUDOS EM DADOS")
    print("=" * 60)
    print("\nOlá! Sou sua assistente especializada em dados.")
    print("Digite sua pergunta ou 'sair' para encerrar.\n")
    print("📚 Tópicos disponíveis:")
    for topic in kb.get_topics_list():
        print(f"   • {topic}")
    print("\n" + "=" * 60 + "\n")
    
    while True:
        try:
            question = input("👤 Você: ").strip()
            
            if not question:
                continue
                
            if question.lower() in ['sair', 'exit', 'quit', 'q']:
                print("\n👋 Até logo! Bons estudos!")
                break
            
            print("\n🤖 Assistente:\n")
            answer = kb.find_answer(question)
            print(answer)
            print("\n" + "-" * 60 + "\n")
            
        except KeyboardInterrupt:
            print("\n\n👋 Até logo! Bons estudos!")
            break
        except Exception as e:
            print(f"\n❌ Erro: {str(e)}\n")

if __name__ == "__main__":
    main()
