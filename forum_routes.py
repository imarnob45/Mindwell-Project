from flask import Blueprint, request, jsonify
from db_connect import execute_query

forum_bp = Blueprint('forum', __name__)

# --- GET ALL POSTS (TOPICS) ---
@forum_bp.route('/posts', methods=['GET'])
def get_all_posts():
    query = """
        SELECT 
            p.Post_ID,
            p.Title,
            p.Created_At,
            u.Name AS Author_Name,
            (SELECT COUNT(*) FROM forum_replies WHERE Post_ID = p.Post_ID) AS Reply_Count
        FROM forum_posts p
        JOIN users u ON p.User_ID = u.User_ID
        ORDER BY p.Created_At DESC
    """
    posts = execute_query(query)
    if posts:
        for post in posts:
            post['Created_At'] = post['Created_At'].strftime('%Y-%m-%d %H:%M')
    return jsonify({"status": "success", "posts": posts or []})

# --- GET A SINGLE POST AND ITS REPLIES ---
@forum_bp.route('/post/<int:post_id>', methods=['GET'])
def get_post_details(post_id):
    # Get the main post
    post_query = """
        SELECT p.Post_ID, p.Title, p.Content, p.Created_At, u.Name AS Author_Name
        FROM forum_posts p
        JOIN users u ON p.User_ID = u.User_ID
        WHERE p.Post_ID = %s
    """
    post_res = execute_query(post_query, (post_id,))
    if not post_res:
        return jsonify({"status": "error", "message": "Post not found"}), 404
    
    post = post_res[0]
    post['Created_At'] = post['Created_At'].strftime('%Y-%m-%d %H:%M')

    # Get replies for the post
    replies_query = """
        SELECT r.Content, r.Created_At, u.Name AS Author_Name
        FROM forum_replies r
        JOIN users u ON r.User_ID = u.User_ID
        WHERE r.Post_ID = %s
        ORDER BY r.Created_At ASC
    """
    replies = execute_query(replies_query, (post_id,))
    if replies:
        for reply in replies:
            reply['Created_At'] = reply['Created_At'].strftime('%Y-%m-%d %H:%M')
            
    return jsonify({"status": "success", "post": post, "replies": replies or []})

# --- CREATE A NEW POST ---
@forum_bp.route('/posts', methods=['POST'])
def create_post():
    data = request.json
    user_id = data.get('user_id')
    title = data.get('title')
    content = data.get('content')

    if not all([user_id, title, content]):
        return jsonify({"status": "error", "message": "Missing required fields"}), 400

    query = "INSERT INTO forum_posts (User_ID, Title, Content) VALUES (%s, %s, %s)"
    new_post_id = execute_query(query, (user_id, title, content))
    
    return jsonify({"status": "success", "message": "Post created", "post_id": new_post_id})

# --- ADD A REPLY TO A POST ---
@forum_bp.route('/replies', methods=['POST'])
def add_reply():
    data = request.json
    user_id = data.get('user_id')
    post_id = data.get('post_id')
    content = data.get('content')

    if not all([user_id, post_id, content]):
        return jsonify({"status": "error", "message": "Missing required fields"}), 400

    query = "INSERT INTO forum_replies (Post_ID, User_ID, Content) VALUES (%s, %s, %s)"
    execute_query(query, (post_id, user_id, content))
    
    return jsonify({"status": "success", "message": "Reply added"})
