def manage_tags(existing_tags: dict, *simple_tags, **key_value_tags) -> dict:
    """
    Applies simple and key-value tags to an existing dictionary of tags.

    Args:
        existing_tags: The initial dictionary of tags.
        *simple_tags: Positional string arguments to be added as tags with a
                      value of 'true'. Duplicates should be ignored.
        **key_value_tags: Keyword arguments to be added or used to overwrite
                          existing tags.

    Returns:
        A new dictionary with all tags merged.
    """
    
    single_tags = [*simple_tags]  
    simp_tags = {}

    for tag in single_tags:
        simp_tags[tag] = 'true' 
    # print(true_tags)
    
    kv_tags = {**key_value_tags}
    # print(kv_tags)
    
    merged_tags = {}
    merged_tags = existing_tags | simp_tags | kv_tags
    # print(merged_tags)

    return merged_tags


print(
    manage_tags(
        {'owner': 'dev-team', 'env': 'dev'}, 
        'billable', 
        env='staging'
    )
)