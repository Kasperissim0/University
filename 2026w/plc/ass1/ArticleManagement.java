import java.util.ArrayList;
import java.util.List;
import java.util.stream.Collectors;

public class ArticleManagement {
	private ArticleDAO data;
	
	public ArticleManagement(ArticleDAO obj) {
		this.data = obj;
	}
	
	public List<Article> getAllArticles() {
		return data.getArticleList();
	}
	public Article       getArticleWithID(int id) {
		var article = data.getArticle(id);
		
	    if (article == null) throw new IllegalArgumentException("Error: Article not found. (id=%d)".formatted(id));
	    return article;
	}
	public void          addArticle(Article article) {
		data.saveArticle(article);
	}
	public void          removeArticle(Article article) {
		data.deleteArticle(article.getId());
	}
	public void          removeArticle(int id) {
		data.deleteArticle(id);
	}
	public int           countArticleAmountOfType() {
		return this.getAllArticles().size();
	}
	public int           countArticleAmountOfType(Class<?> type) {
		return (int) this.getAllArticles().stream()
						 .filter(type::isInstance)
						 .count();
	}
	public double        getMeanPriceOfAllArticles() {
		return this.getAllArticles().stream()
				   .mapToDouble(Article::getPrice)
				   .average().orElse(0);
	}
	public List<Integer> getOldestArticleIDs() {
		final var articles = this.getAllArticles();                                         if (articles.isEmpty()) return new ArrayList<Integer>();
		final var oldest   = articles.stream().mapToInt(Article::getYear).min().orElse(-1); if (oldest == -1)       return new ArrayList<Integer>();
		
		return articles.stream()
					   .filter(article -> (article.getYear() == oldest))
					   .map(Article::getId)
					   .collect(Collectors.toList());
	}
}