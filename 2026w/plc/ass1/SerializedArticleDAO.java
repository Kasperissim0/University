import java.io.*;
import java.util.ArrayList;
import java.util.List;

public class SerializedArticleDAO implements ArticleDAO {
	private String storage;

	public SerializedArticleDAO(String fileName) {
		this.storage = fileName;
	}

	@SuppressWarnings("unchecked") @Override public List<Article> getArticleList() {
		var file = new File(storage);
		
		if (file.exists() && file.length() != 0) {
			try (var stream = new ObjectInputStream(new FileInputStream(storage))) {
				return (List<Article>) stream.readObject();
			} catch (IOException | ClassNotFoundException e) {
				ArticleCLI.quit();
//		        System.out.println("Error during deserialization.");
//		        System.exit(1);
		    }
		}
		return new ArrayList<>();
	}

	private void overwriteStorageWith(List<Article> articles) {
		try (ObjectOutputStream stream = new ObjectOutputStream(new FileOutputStream(storage))) {
            stream.writeObject(articles);
        } catch (IOException e) {
        	ArticleCLI.quit();
//          System.out.println("Error during serialization.");
//          System.exit(1);
        }
	}
	
	@Override public Article getArticle(int id) {
		for (final var article : this.getArticleList())
			if (article.getId() == id)
				return article;
		return null;
	}

	@Override public void saveArticle(Article article) {
		if (this.getArticle(article.getId()) != null) 
			throw new IllegalArgumentException("Error: Article already exists. (id=%d)".formatted(article.getId()));
		var articles = this.getArticleList();
		
		articles.add(article); this.overwriteStorageWith(articles);
	}

	@Override public void deleteArticle(int id) {
		var articles = this.getArticleList();
		final var deleted = articles.removeIf(article -> (article.getId() == id)); 
		
		if (!deleted) throw new IllegalArgumentException("Error: Article not found. (id=%d)".formatted(id));
		this.overwriteStorageWith(articles);
		
	}

}