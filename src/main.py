from pathlib import Path
from docling.document_converter import DocumentConverter
from typing import List

class DocklingDocumentParser():
    """
    Simple document parser that converts Excel and PDF files to Markdown.
    
    Supported formats:
    - PDF (.pdf)
    - Excel (.xlsx, .xls)
    """

    def __init__(self, output_dir: str):
        """
        Initialize the parser with the PDF file path and output directory.
        
        Args:
            output_dir (str): Directory to save the converted markdown files.
        """
        # Use provided output_dir or default to the current working directory
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)

        # Initialize Dockling converter
        self.converter = DocumentConverter()

        print(f"✅ DoclingDocumentParser initialized")

    def parse_file(self, file_path: str):
        """
        Parse a single file and convert to Markdown.
        
        Args:
            file_path (str): Path to the file to be converted.
        
        Returns:
            str: Path to the generated markdown file.
        """        
        # Convert the PDF document
        input_path = Path(file_path)
        
        # Validate input file
        if not input_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        if input_path.suffix.lower() not in ['.pdf', '.xlsx', '.xls']:
            raise ValueError(f"Unsupported file format: {input_path.suffix}")
        
        print(f"\n📄 Processing: {input_path.name}")
        
        # Convert document using Docling
        result = self.converter.convert(str(input_path))
        
        # Export to Markdown
        markdown_content = result.document.export_to_markdown()
        
        # Save markdown file
        output_file = self.output_dir / f"{input_path.stem}.md"
        output_file.write_text(markdown_content, encoding='utf-8')
        
        print(f"✓ Converted successfully")
        print(f"✓ Saved to: {output_file.absolute()}")
        
        return str(output_file)

    def parse_batch(self, file_paths: List[str]) -> List[str]:
        """
        Parse multiple files in batch.
        
        Args:
            file_paths: List of file paths to process
            
        Returns:
            List of paths to generated markdown files
        """
        output_files = []
        
        print(f"\n🚀 Starting batch processing ({len(file_paths)} files)")
        print("=" * 60)
        
        for i, file_path in enumerate(file_paths, 1):
            try:
                print(f"\n[{i}/{len(file_paths)}]", end=" ")
                output_file = self.parse_file(file_path)
                output_files.append(output_file)
            except Exception as e:
                print(f"✗ Error processing {file_path}: {str(e)}")
                continue
        
        print("\n" + "=" * 60)
        print(f"✓ Batch processing complete: {len(output_files)}/{len(file_paths)} successful")
        
        return output_files

    def parse_directory(self, directory: str, recursive: bool = False) -> List[str]:
        """
        Parse all supported files in a directory.
        
        Args:
            directory: Path to directory containing files
            recursive: If True, search subdirectories recursively
            
        Returns:
            List of paths to generated markdown files
        """
        dir_path = Path(directory)
        
        if not dir_path.exists() or not dir_path.is_dir():
            raise NotADirectoryError(f"Directory not found: {directory}")
        
        # Find all supported files
        patterns = ['*.pdf', '*.xlsx', '*.xls']
        file_paths = []
        
        for pattern in patterns:
            if recursive:
                file_paths.extend(dir_path.rglob(pattern))
            else:
                file_paths.extend(dir_path.glob(pattern))
        
        file_paths = [str(f) for f in file_paths]
        
        if not file_paths:
            print(f"⚠ No supported files found in {directory}")
            return []
        
        return self.parse_batch(file_paths)

def main():
    """
    Example usage of the DoclingParser.
    """
    # Initialize parser
    parser = DocklingDocumentParser(output_dir="markdown_output")
    
    # Example 1: Parse a single file
    parser.parse_file("/Users/ooodevops/Downloads/course-selector-opt2.xlsx")
    
    # Example 2: Parse multiple files
    # files = ["document1.pdf", "spreadsheet1.xlsx", "report.pdf"]
    # parser.parse_batch(files)
    
    # Example 3: Parse all files in a directory
    # parser.parse_directory("input_documents", recursive=True)
    
    print("\n" + "=" * 60)
    print("DoclingParser is ready!")
    print("=" * 60)


if __name__ == "__main__":
    main()
