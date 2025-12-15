import PyPDF2
import pdfplumber
from bs4 import BeautifulSoup
import requests
from typing import Dict, Any, List
import io

from app.services.embedding_service import embedding_service
from app.services.db_service import db_service
from app.models.models import Dataset


class IngestService:
    """Service for ingesting data from multiple sources"""
    
    def ingest_pdf(self, file_content: bytes, filename: str) -> Dict[str, Any]:
        """Ingest PDF file and extract text"""
        try:
            # Extract text using PyPDF2
            pdf_reader = PyPDF2.PdfReader(io.BytesIO(file_content))
            text_content = ""
            
            for page in pdf_reader.pages:
                text_content += page.extract_text() + "\n\n"
            
            # Generate embedding
            embedding_id = embedding_service.store_embedding(
                text=text_content,
                source_type="dataset",
                embedding_metadata={"filename": filename, "type": "pdf"}
            )
            
            # Store dataset
            with db_service.get_db() as db:
                dataset = Dataset(
                    source_type="pdf",
                    source_name=filename,
                    content=text_content,
                    raw_data={"page_count": len(pdf_reader.pages)},
                    embedding_id=embedding_id
                )
                db.add(dataset)
                db.commit()
                db.refresh(dataset)
                
                return {
                    "id": dataset.id,
                    "source_type": "pdf",
                    "source_name": filename,
                    "embedding_id": embedding_id,
                    "status": "success",
                    "message": f"Successfully ingested PDF with {len(pdf_reader.pages)} pages"
                }
        
        except Exception as e:
            return {
                "status": "error",
                "message": f"Failed to ingest PDF: {str(e)}"
            }
    
    def ingest_text(self, text_content: str, source_name: str) -> Dict[str, Any]:
        """Ingest plain text"""
        try:
            # Generate embedding
            embedding_id = embedding_service.store_embedding(
                text=text_content,
                source_type="dataset",
                embedding_metadata={"type": "text", "source": source_name}
            )
            
            # Store dataset
            with db_service.get_db() as db:
                dataset = Dataset(
                    source_type="text",
                    source_name=source_name,
                    content=text_content,
                    embedding_id=embedding_id
                )
                db.add(dataset)
                db.commit()
                db.refresh(dataset)
                
                return {
                    "id": dataset.id,
                    "source_type": "text",
                    "source_name": source_name,
                    "embedding_id": embedding_id,
                    "status": "success",
                    "message": f"Successfully ingested text ({len(text_content)} characters)"
                }
        
        except Exception as e:
            return {
                "status": "error",
                "message": f"Failed to ingest text: {str(e)}"
            }
    
    def ingest_url(self, url: str) -> Dict[str, Any]:
        """Scrape URL and ingest content"""
        try:
            # Fetch URL content
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            # Parse HTML
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract text from paragraphs and headings
            text_elements = soup.find_all(['p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6'])
            text_content = "\n\n".join([elem.get_text().strip() for elem in text_elements])
            
            # Generate embedding
            embedding_id = embedding_service.store_embedding(
                text=text_content,
                source_type="dataset",
                embedding_metadata={"type": "url", "url": url}
            )
            
            # Store dataset
            with db_service.get_db() as db:
                dataset = Dataset(
                    source_type="url",
                    source_name=url,
                    content=text_content,
                    raw_data={"title": soup.title.string if soup.title else ""},
                    embedding_id=embedding_id
                )
                db.add(dataset)
                db.commit()
                db.refresh(dataset)
                
                return {
                    "id": dataset.id,
                    "source_type": "url",
                    "source_name": url,
                    "embedding_id": embedding_id,
                    "status": "success",
                    "message": f"Successfully scraped and ingested URL ({len(text_content)} characters)"
                }
        
        except Exception as e:
            return {
                "status": "error",
                "message": f"Failed to ingest URL: {str(e)}"
            }
    
    def get_datasets(self, source_type: Optional[str] = None, limit: int = 50) -> List[Dict[str, Any]]:
        """Retrieve stored datasets"""
        try:
            with db_service.get_db() as db:
                query = db.query(Dataset)
                
                if source_type:
                    query = query.filter(Dataset.source_type == source_type)
                
                datasets = query.order_by(Dataset.created_at.desc()).limit(limit).all()
                
                return [
                    {
                        "id": ds.id,
                        "source_type": ds.source_type,
                        "source_name": ds.source_name,
                        "content_preview": ds.content[:200] + "..." if len(ds.content) > 200 else ds.content,
                        "embedding_id": ds.embedding_id,
                        "created_at": ds.created_at.isoformat()
                    }
                    for ds in datasets
                ]
        
        except Exception as e:
            return []


# Global ingest service instance
ingest_service = IngestService()
