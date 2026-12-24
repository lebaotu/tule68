makeLesson("S388", {
  "scripts": [
    [
      0,
      [
        "receive",
        "Nối"
      ],
      [
        "set",
        "i",
        1
      ],
      [
        "set",
        "Nay",
        1
      ],
      [
        "set",
        "Dài",
        1
      ],
      [
        "repeat",
        [
          "length",
          "Dãy"
        ],
        [
          [
            "set",
            "Nghỉ",
            [
              "item",
              [
                "var",
                "i"
              ],
              "Dãy"
            ]
          ],
          [
            "add",
            "i",
            1
          ],
          [
            "either",
            [
              "hoặc",
              [
                "<",
                [
                  "var",
                  "Nghỉ"
                ],
                [
                  "var",
                  "Ngưỡng"
                ]
              ],
              [
                "=",
                [
                  "var",
                  "Nghỉ"
                ],
                [
                  "var",
                  "Ngưỡng"
                ]
              ]
            ],
            [
              [
                "add",
                "Nay",
                1
              ],
              [
                "if",
                [
                  ">",
                  [
                    "var",
                    "Nay"
                  ],
                  [
                    "var",
                    "Dài"
                  ]
                ],
                [
                  [
                    "set",
                    "Dài",
                    [
                      "var",
                      "Nay"
                    ]
                  ]
                ]
              ]
            ],
            [
              [
                "set",
                "Nay",
                1
              ]
            ]
          ]
        ]
      ],
      [
        "either",
        [
          ">",
          [
            "var",
            "Dài"
          ],
          1
        ],
        [
          [
            "send",
            "Giữ"
          ],
          [
            "say",
            [
              "join",
              "Chuỗi ",
              [
                "var",
                "Dài"
              ]
            ]
          ]
        ],
        [
          [
            "say",
            "Đứt"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "flag"
      ],
      [
        "set",
        "Khóa",
        0
      ],
      [
        "set",
        "Ngưỡng",
        2
      ],
      [
        "wipe",
        "Dãy"
      ],
      [
        "push",
        1,
        "Dãy"
      ],
      [
        "push",
        4,
        "Dãy"
      ],
      [
        "push",
        2,
        "Dãy"
      ],
      [
        "push",
        1,
        "Dãy"
      ],
      [
        "push",
        5,
        "Dãy"
      ],
      [
        "push",
        1,
        "Dãy"
      ],
      [
        "go",
        -30,
        10
      ],
      [
        "say",
        "Nối bông"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "if",
        [
          "=",
          [
            "var",
            "Khóa"
          ],
          0
        ],
        [
          [
            "set",
            "Khóa",
            1
          ],
          [
            "send",
            "Nối"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Giữ"
      ],
      [
        "wear",
        "Hai"
      ]
    ],
    [
      3,
      [
        "receive",
        "Giữ"
      ],
      [
        "wear",
        "Hai"
      ]
    ],
    [
      2,
      [
        "receive",
        "Giữ"
      ],
      [
        "set",
        "Biển",
        [
          "var",
          "Dài"
        ]
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "i",
    "Nghỉ",
    "Ngưỡng",
    "Nay",
    "Dài",
    "Biển"
  ],
  "lists": {
    "Dãy": []
  },
  "hiddenVars": [
    "Khóa",
    "i",
    "Nghỉ"
  ],
  "bugs": [
    {
      "path": [
        1,
        7
      ],
      "kind": "variable",
      "wrong": [
        "push",
        4,
        "Dãy"
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "Ngưỡng": 2,
    "Nay": 2,
    "Dài": 3,
    "Biển": 3,
    "list": "1,4,2,1,5,1",
    "say": "Chuỗi 3",
    "x": -30,
    "startX": -30
  },
  "hint": "Kéo dài một khoảng nghỉ:Đổi khoảng nghỉ từ 2 thành 4.",
  "positions": [
    [
      -30,
      10
    ],
    [
      90,
      28
    ],
    [
      -140,
      70
    ],
    [
      8,
      -30
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    36,
    48
  ],
  "layers": [
    4,
    3,
    2,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Ong. Chuỗi hoa tiếp tục khi khoảng nghỉ nhỏ hơn hoặc bằng ngưỡng. Ong giữ chuỗi dài nhất.",
    "call": "Hiện chuỗi liên tục dài nhất trong mùa",
    "alt": 4
  },
  "dense": true
});
